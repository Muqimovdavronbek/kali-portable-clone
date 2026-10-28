#!/usr/bin/env python3
"""Install the helper in the current user's local directories; no network."""
import os
from pathlib import Path
import shlex
import shutil
import sys

if sys.version_info < (3, 10):
    raise SystemExit("Python 3.10 yoki yangirog‘i kerak.")
if sys.platform != "linux":
    raise SystemExit("Ushbu yordamchi Linux uchun.")
if os.geteuid() == 0:
    raise SystemExit("O‘rnatishda sudo ishlatmang: python3 install.py")

root = Path(__file__).resolve().parent
data = Path(os.environ.get("XDG_DATA_HOME", str(Path.home() / ".local/share"))) / "kali-portable-clone"
binary = Path.home() / ".local/bin/kali-clone"
marker = "# installed-by-kali-portable-clone\n"
if binary.exists() and marker not in binary.read_text():
    raise SystemExit(f"Mavjud fayl boshqa dasturga tegishli: {binary}")
data.mkdir(parents=True, exist_ok=True)
binary.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(root / "kali_clone.py", data / "kali_clone.py")
binary.write_text("#!/bin/sh\n" + marker + "exec python3 " + shlex.quote(str(data / "kali_clone.py")) + ' "$@"\n')
binary.chmod(0o755)
print(f"O‘rnatildi: {binary}")
print(f"Tekshirish: {binary} doctor")
print("Agar kali-clone topilmasa, yangi terminal oching yoki to‘liq manzilni ishlating.")
