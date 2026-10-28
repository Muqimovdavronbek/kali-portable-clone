"""No real disk I/O: synthetic lsblk trees and mocked write commands."""
import argparse
import copy
import hashlib
import io
from pathlib import Path
import stat
import tempfile
import unittest
from unittest.mock import patch

import kali_clone as kc


def node(path, size, tran, children=None, **extra):
    value = {"path": path, "name": path, "size": size, "type": "disk",
             "tran": tran, "ro": False, "model": "DEMO_MODEL", "serial": "DEMO_SERIAL",
             "maj:min": "8:16", "log-sec": 512, "mountpoints": [None]}
    if children:
        value["children"] = children
    value.update(extra)
    return value


def fixture():
    root = {"path": "/dev/nvme0n1p2", "name": "/dev/nvme0n1p2", "type": "part",
            "fstype": "ext4", "size": 480_000_000_000, "mountpoints": ["/"]}
    return {"blockdevices": [node("/dev/nvme0n1", 512_000_000_000, "nvme", [root]),
                             node("/dev/sda", 1_000_000_000_000, "usb"),
                             node("/dev/sdb", 32_000_000_000, "usb")]}


class PlanTests(unittest.TestCase):
    def setUp(self):
        self.tree = fixture()

    def test_valid_plan_is_read_only(self):
        p = kc.clone_plan(self.tree, "/dev/nvme0n1", "/dev/sda")
        self.assertEqual(p["mode"], "READ_ONLY_PLAN")
        self.assertEqual(p["source_mounts"], ["/"])
        self.assertEqual(p["menus"][-1], "disk_to_local_disk")

    def test_equal_size_target_allowed(self):
        self.tree["blockdevices"][1]["size"] = 512_000_000_000
        kc.clone_plan(self.tree, "/dev/nvme0n1", "/dev/sda")

    def test_smaller_target_rejected(self):
        with self.assertRaises(kc.SafetyError):
            kc.clone_plan(self.tree, "/dev/nvme0n1", "/dev/sdb")

    def test_source_and_target_same_rejected(self):
        with self.assertRaises(kc.SafetyError):
            kc.clone_plan(self.tree, "/dev/sda", "/dev/sda")

    def test_partition_is_not_whole_disk(self):
        with self.assertRaises(kc.SafetyError):
            kc.disk(self.tree, "/dev/nvme0n1p2")

    def test_internal_target_rejected_even_when_unmounted(self):
        self.tree["blockdevices"][0].pop("children")
        with self.assertRaises(kc.SafetyError):
            kc.writable_usb(self.tree, "/dev/nvme0n1")

    def test_read_only_rejected_for_both_formats(self):
        for value in (True, "1"):
            with self.subTest(ro=value):
                self.tree["blockdevices"][1]["ro"] = value
                with self.assertRaises(kc.SafetyError):
                    kc.writable_usb(self.tree, "/dev/sda")

    def test_nested_root_mount_rejected(self):
        self.tree["blockdevices"][1]["children"] = [
            {"path": "/dev/sda1", "type": "part", "children": [
                {"path": "/dev/mapper/root", "type": "crypt", "mountpoints": ["/"]}]}]
        with self.assertRaises(kc.SafetyError):
            kc.writable_usb(self.tree, "/dev/sda")

    def test_swap_and_user_mount_rejected(self):
        for mount in ("[SWAP]", "/media/demo", "/home"):
            with self.subTest(mount=mount):
                self.tree["blockdevices"][1]["children"] = [
                    {"path": "/dev/sda1", "type": "part", "mountpoints": [mount]}]
                with self.assertRaises(kc.SafetyError):
                    kc.writable_usb(self.tree, "/dev/sda")

    def test_multiple_mountpoints_rejected(self):
        self.tree["blockdevices"][1]["mountpoints"] = [None, "/mnt/backup"]
        with self.assertRaises(kc.SafetyError):
            kc.writable_usb(self.tree, "/dev/sda")

    def test_zero_capacity_rejected(self):
        self.tree["blockdevices"][1]["size"] = 0
        with self.assertRaises(kc.SafetyError):
            kc.disk(self.tree, "/dev/sda")

    def test_512_to_4kn_rejected(self):
        self.tree["blockdevices"][1]["log-sec"] = 4096
        with self.assertRaises(kc.SafetyError):
            kc.clone_plan(self.tree, "/dev/nvme0n1", "/dev/sda")

    def test_unknown_sector_size_rejected(self):
        self.tree["blockdevices"][1]["log-sec"] = None
        with self.assertRaises(kc.SafetyError):
            kc.clone_plan(self.tree, "/dev/nvme0n1", "/dev/sda")

    def test_missing_device_rejected(self):
        with self.assertRaises(kc.SafetyError):
            kc.lookup(self.tree, "/dev/no-such-device")

    def test_false_read_only_values_accepted(self):
        for value in (False, "0", 0):
            with self.subTest(value=value):
                self.tree["blockdevices"][1]["ro"] = value
                kc.writable_usb(self.tree, "/dev/sda")


class FlashTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.image = Path(self.tmp.name) / "demo.iso"
        payload = bytearray(65536)
        payload[32769:32774] = b"CD001"
        self.image.write_bytes(payload)
        self.digest = hashlib.sha256(payload).hexdigest()
        self.args = argparse.Namespace(iso=str(self.image), sha256=self.digest,
                                      device="/dev/sdb", write=False)
        self.tree = fixture()

    def do_flash(self, **patches):
        stack = []
        defaults = {"kali_clone.snapshot": {"return_value": self.tree},
                    "kali_clone.os.geteuid": {"return_value": 0},
                    "kali_clone.sys.stdin.isatty": {"return_value": True},
                    "kali_clone.subprocess.run": {},
                    "kali_clone.os.sync": {},
                    "kali_clone.shutil.which": {"return_value": "/usr/bin/dd"}}
        defaults.update(patches)
        try:
            mocks = {}
            for name, kwargs in defaults.items():
                manager = patch(name, **kwargs)
                stack.append(manager)
                mocks[name] = manager.start()
            with patch("sys.stdout", new=io.StringIO()):
                result = kc.flash(self.args)
            return result, mocks
        finally:
            for manager in reversed(stack):
                manager.stop()

    def test_default_dry_run_never_calls_dd(self):
        result, mocks = self.do_flash()
        self.assertEqual(result, 0)
        mocks["kali_clone.subprocess.run"].assert_not_called()
        mocks["kali_clone.os.sync"].assert_not_called()

    def test_bad_hash_rejected_before_disk_probe(self):
        self.args.sha256 = "0" * 64
        with patch("kali_clone.snapshot") as probe, self.assertRaises(kc.SafetyError):
            kc.flash(self.args)
        probe.assert_not_called()

    def test_placeholder_hash_rejected(self):
        self.args.sha256 = "RASMIY_SHA256"
        with self.assertRaises(kc.SafetyError):
            kc.flash(self.args)

    def test_non_iso_rejected(self):
        self.image.write_bytes(b"not an iso")
        self.args.sha256 = hashlib.sha256(self.image.read_bytes()).hexdigest()
        with self.assertRaises(kc.SafetyError):
            kc.flash(self.args)

    def test_too_large_image_rejected(self):
        self.tree["blockdevices"][2]["size"] = 100
        with self.assertRaises(kc.SafetyError):
            self.do_flash()

    def test_write_requires_root(self):
        self.args.write = True
        with self.assertRaises(kc.SafetyError):
            self.do_flash(**{"kali_clone.os.geteuid": {"return_value": 1000}})

    def test_write_rejects_piped_confirmation(self):
        self.args.write = True
        with self.assertRaises(kc.SafetyError):
            self.do_flash(**{"kali_clone.sys.stdin.isatty": {"return_value": False}})

    def test_wrong_confirmation_never_writes(self):
        self.args.write = True
        with patch("builtins.input", return_value="yes"), patch("kali_clone.subprocess.run") as writer:
            with self.assertRaises(kc.SafetyError):
                self.do_flash()
            writer.assert_not_called()

    def test_changed_device_rejected(self):
        self.args.write = True
        changed = copy.deepcopy(self.tree)
        changed["blockdevices"][2]["serial"] = "OTHER_DISK"
        token = kc.confirmation(self.tree["blockdevices"][2])
        with patch("builtins.input", return_value=token), self.assertRaises(kc.SafetyError):
            self.do_flash(**{"kali_clone.snapshot": {"side_effect": [self.tree, changed]}})

    def test_new_mount_after_confirmation_rejected(self):
        self.args.write = True
        changed = copy.deepcopy(self.tree)
        changed["blockdevices"][2]["mountpoints"] = ["/media/automounted"]
        token = kc.confirmation(self.tree["blockdevices"][2])
        with patch("builtins.input", return_value=token), self.assertRaises(kc.SafetyError):
            self.do_flash(**{"kali_clone.snapshot": {"side_effect": [self.tree, changed]}})

    def test_iso_changed_during_confirmation_rejected(self):
        self.args.write = True
        token = kc.confirmation(self.tree["blockdevices"][2])
        def change(_prompt):
            with self.image.open("ab") as handle:
                handle.write(b"changed")
            return token
        with patch("builtins.input", side_effect=change), self.assertRaises(kc.SafetyError):
            self.do_flash()

    def test_confirmed_write_builds_exact_dd_command_without_shell(self):
        self.args.write = True
        token = kc.confirmation(self.tree["blockdevices"][2])
        real_stat = Path.stat
        def fake_os_stat(path, *args, **kwargs):
            if str(path) == "/dev/sdb":
                return type("BlockStat", (), {"st_mode": stat.S_IFBLK})()
            return self.original_os_stat(path, *args, **kwargs)
        import os
        self.original_os_stat = os.stat
        with patch("builtins.input", return_value=token), patch("kali_clone.os.stat", side_effect=fake_os_stat):
            result, mocks = self.do_flash()
        self.assertEqual(result, 0)
        mocks["kali_clone.subprocess.run"].assert_called_once_with(
            ["/usr/bin/dd", f"if={self.image}", "of=/dev/sdb", "bs=4M", "status=progress", "conv=fsync"],
            check=True)
        mocks["kali_clone.os.sync"].assert_called_once()

    def test_yes_flag_does_not_exist(self):
        with patch("sys.stderr", new=io.StringIO()), self.assertRaises(SystemExit):
            kc.parser().parse_args(["flash", "--iso", "a", "--device", "b", "--sha256", "c", "--yes"])


if __name__ == "__main__":
    unittest.main()
