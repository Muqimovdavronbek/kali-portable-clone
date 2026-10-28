#!/usr/bin/env python3
"""Kali Portable Clone: inspection, planning, and guarded USB ISO writing.

This program never clones an operating-system disk and never formats an ESP.
Actual system cloning is performed interactively by Clonezilla Live.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import shlex
import shutil
import stat
import subprocess
import sys
from typing import Any

VERSION = "1.0.0"
LSBLK_COLUMNS = (
    "NAME,PATH,SIZE,TYPE,FSTYPE,MOUNTPOINTS,MODEL,SERIAL,TRAN,RO,"
    "PTTYPE,PARTTYPE,UUID,PKNAME,MAJ:MIN,LOG-SEC"
)


class SafetyError(Exception):
    """A missing prerequisite or a rejected disk operation."""


def run(args: list[str]) -> str:
    return subprocess.run(args, check=True, text=True, capture_output=True).stdout


def snapshot() -> dict[str, Any]:
    if sys.platform != "linux":
        raise SafetyError("Bu yordamchi Linux uchun. Windows ichidan disk yozilmaydi.")
    if not shutil.which("lsblk"):
        raise SafetyError("lsblk topilmadi. Distributivning util-linux paketini o‘rnating.")
    return json.loads(run(["lsblk", "--json", "--bytes", "--paths", "--output", LSBLK_COLUMNS]))


def nodes(tree: dict[str, Any]):
    def walk(node):
        yield node
        for child in node.get("children", []):
            yield from walk(child)
    for root in tree.get("blockdevices", []):
        yield from walk(root)


def device_path(node: dict[str, Any]) -> str:
    return str(node.get("path") or node.get("name") or "")


def lookup(tree: dict[str, Any], path: str) -> dict[str, Any]:
    canonical = os.path.realpath(path)
    found = [n for n in nodes(tree) if device_path(n) == canonical]
    if not found:
        raise SafetyError(f"Qurilma topilmadi: {canonical}. lsblk natijasini yangilang.")
    return found[0]


def descendants(node: dict[str, Any]):
    yield node
    for child in node.get("children", []):
        yield from descendants(child)


def mountpoints(node: dict[str, Any]) -> list[str]:
    result = []
    for n in descendants(node):
        values = n.get("mountpoints", [])
        if isinstance(values, str):
            values = [values]
        for value in values or []:
            if value:
                result.append(str(value))
        # Older or supplied snapshots can use singular mountpoint.
        if n.get("mountpoint"):
            result.append(str(n["mountpoint"]))
    return sorted(set(result))


def is_read_only(value: Any) -> bool:
    return str(value).lower() in ("1", "true", "yes")


def disk(tree: dict[str, Any], path: str) -> dict[str, Any]:
    node = lookup(tree, path)
    if node.get("type") != "disk":
        raise SafetyError("Butun diskni tanlang; bo‘lim, LVM yoki loop qurilmasini tanlamang.")
    if int(node.get("size") or 0) <= 0:
        raise SafetyError("Disk sig‘imi aniqlanmadi.")
    return node


def writable_usb(tree: dict[str, Any], path: str) -> dict[str, Any]:
    node = disk(tree, path)
    if node.get("tran") != "usb":
        raise SafetyError("Yozish faqat TRAN=usb bo‘lgan tashqi butun diskka ruxsat etiladi.")
    if is_read_only(node.get("ro")):
        raise SafetyError("Disk yozishdan himoyalangan (RO).")
    mounted = mountpoints(node)
    if mounted:
        raise SafetyError("Disk yoki uning bo‘limlari foydalanilmoqda: " + ", ".join(mounted)
                          + ". Avval Disks dasturida ajrating; swap bo‘lsa uni ham to‘xtating.")
    return node


def fingerprint(node: dict[str, Any]) -> tuple:
    return tuple(node.get(k) for k in ("path", "size", "model", "serial", "tran", "maj:min", "log-sec"))


def summary(node: dict[str, Any]) -> dict[str, Any]:
    return {"path": device_path(node), "bytes": int(node["size"]),
            "GiB": round(int(node["size"]) / 1024**3, 2),
            "model": (node.get("model") or "").strip(),
            "serial": (node.get("serial") or "").strip(),
            "transport": node.get("tran"), "logical_sector": node.get("log-sec")}


def clone_plan(tree: dict[str, Any], source: str, target: str) -> dict[str, Any]:
    src = disk(tree, source)
    dst = writable_usb(tree, target)
    if device_path(src) == device_path(dst):
        raise SafetyError("Manba va nishon bitta disk bo‘lishi mumkin emas.")
    if int(dst["size"]) < int(src["size"]):
        raise SafetyError("Oddiy klonlash uchun nishonning umumiy sig‘imi manbadan kam bo‘lmasin.")
    if not src.get("log-sec") or not dst.get("log-sec"):
        raise SafetyError("Mantiqiy sektor o‘lchami aniqlanmadi; avtomatik reja to‘xtatildi.")
    if int(src["log-sec"]) != int(dst["log-sec"]):
        raise SafetyError("Mantiqiy sektor o‘lchamlari farq qiladi; bu oddiy yo‘riqnoma bunga mos emas.")
    return {"mode": "READ_ONLY_PLAN", "source": summary(src), "target": summary(dst),
            "source_mounts": mountpoints(src),
            "menus": ["Start Clonezilla", "device-device", "Beginner", "disk_to_local_disk"],
            "note": "Klonlash alohida Clonezilla Live ichida bajariladi. Nishon to‘liq o‘chadi."
                    " Qayta yuklanganda nomlar o‘zgarishi mumkin: model/serial/hajmni solishtiring."}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(4 * 1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def image_check(image: Path, expected: str) -> Path:
    if not re.fullmatch(r"[0-9a-fA-F]{64}", expected):
        raise SafetyError("Rasmiy manbadan olingan 64 belgili SHA256 talab qilinadi.")
    image = image.expanduser().resolve(strict=True)
    if not image.is_file():
        raise SafetyError("ISO oddiy fayl bo‘lishi kerak.")
    with image.open("rb") as handle:
        handle.seek(16 * 2048 + 1)
        if handle.read(5) != b"CD001":
            raise SafetyError("ISO9660 belgisi topilmadi. Clonezilla amd64 ISO faylini tanlang.")
    if sha256(image) != expected.lower():
        raise SafetyError("SHA256 mos kelmadi. ISO yozilmadi.")
    return image


def confirmation(node: dict[str, Any]) -> str:
    identity = (node.get("serial") or node.get("model") or "NO_ID").strip()
    return f"ERASE {device_path(node)} {node['size']} {identity}"


def flash(args: argparse.Namespace) -> int:
    # --write is separate from planning, and there is deliberately no --yes.
    if args.write and os.geteuid() != 0:
        raise SafetyError("Haqiqiy yozish uchun sudo kerak. Avval --write siz tekshiring.")
    image = image_check(Path(args.iso), args.sha256)
    before = writable_usb(snapshot(), args.device)
    if image.stat().st_size > int(before["size"]):
        raise SafetyError("ISO fleshkaga sig‘maydi.")
    image_identity = (image.stat().st_dev, image.stat().st_ino,
                      image.stat().st_size, image.stat().st_mtime_ns)
    command = ["dd", f"if={image}", f"of={device_path(before)}", "bs=4M", "status=progress", "conv=fsync"]
    print(json.dumps(summary(before), ensure_ascii=False, indent=2))
    print("ISO SHA256: mos. FLESHKADAGI BARCHA MA’LUMOTLAR O‘CHADI.")
    print(shlex.join(command))
    if not args.write:
        print("DRY RUN: hech narsa yozilmadi. Yozish uchun --write va qo‘lda tasdiq kerak.")
        return 0
    if not sys.stdin.isatty():
        raise SafetyError("Interaktiv terminal talab qilinadi; quvurdan avtomatik tasdiq qabul qilinmaydi.")
    token = confirmation(before)
    print("Diskning modeli/serialini yana solishtiring. Davom etish uchun aynan yozing:")
    print(token)
    if input("> ").strip() != token:
        raise SafetyError("Tasdiq mos kelmadi. Hech narsa yozilmadi.")
    after = writable_usb(snapshot(), args.device)
    if fingerprint(before) != fingerprint(after):
        raise SafetyError("Tasdiq vaqtida qurilma almashgan. Yozish bekor qilindi.")
    now = image.stat()
    if image_identity != (now.st_dev, now.st_ino, now.st_size, now.st_mtime_ns):
        raise SafetyError("Tasdiq vaqtida ISO o‘zgargan. Yozish bekor qilindi.")
    if not stat.S_ISBLK(os.stat(device_path(after)).st_mode):
        raise SafetyError("Nishon blok qurilmasi emas.")
    dd = shutil.which("dd")
    if not dd:
        raise SafetyError("GNU dd topilmadi (coreutils paketi).")
    command[0] = dd
    subprocess.run(command, check=True)
    os.sync()
    print("ISO yozildi. Kompyuterni o‘chirib, Boot Menu orqali fleshkadan oching.")
    return 0


def version_info() -> dict[str, Any]:
    info: dict[str, Any] = {"helper": VERSION, "python": platform.python_version(),
                            "architecture": platform.machine(), "kernel": platform.release()}
    for command in ("lsblk", "dd", "grub-install"):
        if shutil.which(command):
            try:
                info[command] = run([command, "--version"]).splitlines()[0]
            except (subprocess.SubprocessError, IndexError):
                info[command] = "version unavailable"
        else:
            info[command] = "not installed"
    release = Path("/etc/os-release")
    if release.is_file():
        info["os_release"] = release.read_text()
    return info


def doctor() -> dict[str, Any]:
    result: dict[str, Any] = {"mode": "READ_ONLY", "versions": version_info(),
                            "boot_mode": "UEFI" if Path("/sys/firmware/efi").is_dir() else "Legacy BIOS",
                            "storage": snapshot(), "mounts": {}}
    if shutil.which("findmnt"):
        for point in ("/", "/home", "/boot", "/boot/efi"):
            if Path(point).exists():
                try:
                    result["mounts"][point] = json.loads(run([
                        "findmnt", "--json", "--target", point, "--output", "TARGET,SOURCE,FSTYPE"]))
                except (subprocess.SubprocessError, json.JSONDecodeError):
                    result["mounts"][point] = "not detected"
    return result


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Kali Portable Clone — tekshirish, reja va ISO yozish")
    p.add_argument("--version", action="version", version=f"kali-clone {VERSION}")
    commands = p.add_subparsers(dest="command", required=True)
    commands.add_parser("doctor", help="Disklar va yuklash rejimini ko‘rish; hech narsa yozmaydi")
    commands.add_parser("versions", help="Mahalliy dastur versiyalarini ko‘rish")
    plan = commands.add_parser("plan", help="Klonlash rejasini ko‘rish; klonlamaydi")
    plan.add_argument("--source", required=True, help="Butun manba disk, masalan /dev/nvme0n1")
    plan.add_argument("--target", required=True, help="Butun tashqi USB disk")
    f = commands.add_parser("flash", help="Clonezilla ISO: odatda dry run; --write bilan yozish")
    f.add_argument("--iso", required=True)
    f.add_argument("--device", required=True, help="Butun USB fleshka diski yoki by-id yo‘li")
    f.add_argument("--sha256", required=True, help="Rasmiy yuklash manbasidagi ishonchli SHA256")
    f.add_argument("--write", action="store_true", help="Fleshka o‘chiriladi; interaktiv tasdiq ham talab qilinadi")
    return p


def main(argv=None) -> int:
    args = parser().parse_args(argv)
    try:
        if args.command == "doctor":
            value = doctor()
        elif args.command == "versions":
            value = version_info()
        elif args.command == "plan":
            value = clone_plan(snapshot(), args.source, args.target)
        else:
            return flash(args)
        print(json.dumps(value, ensure_ascii=False, indent=2))
        return 0
    except (SafetyError, OSError, ValueError, subprocess.SubprocessError) as exc:
        print(f"TO‘XTATILDI: {exc}", file=sys.stderr)
        return 2
    except KeyboardInterrupt:
        print("\nBekor qilindi. Yozish boshlangan bo‘lsa fleshkani qayta tayyorlash kerak.", file=sys.stderr)
        return 130


if __name__ == "__main__":
    raise SystemExit(main())
