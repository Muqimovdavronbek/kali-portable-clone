#!/usr/bin/env python3
"""Remove only this helper's installer-owned files, keeping other content."""
import os
from pathlib import Path

if os.geteuid() == 0:
    raise SystemExit("Sudo ishlatmang.")
binary = Path.home() / ".local/bin/kali-clone"
if binary.is_file() and "# installed-by-kali-portable-clone\n" in binary.read_text():
    binary.unlink()
data = Path(os.environ.get("XDG_DATA_HOME", str(Path.home() / ".local/share"))) / "kali-portable-clone"
program = data / "kali_clone.py"
if program.is_file() and "Kali Portable Clone: inspection" in program.read_text():
    program.unlink()
if data.is_dir() and not any(data.iterdir()):
    data.rmdir()
print("Yordamchi olib tashlandi. Disklar va shaxsiy fayllarga tegilmadi.")
