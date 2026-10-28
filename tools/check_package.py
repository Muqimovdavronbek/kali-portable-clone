#!/usr/bin/env python3
"""Validate local documentation links, media hashes and CLI smoke commands."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
missing = []
for file in list(root.glob("*.md")) + list((root / "docs").glob("*.md")) + [root / "media/README.md"]:
    for target in re.findall(r"\]\(([^)]+)\)", file.read_text()):
        if target.startswith(("http:", "https:", "#", "mailto:")):
            continue
        target = target.split("#", 1)[0]
        if not (file.parent / target).exists():
            missing.append(f"{file.relative_to(root)}: {target}")
if missing:
    raise SystemExit("Broken local links:\n" + "\n".join(missing))
manifest = json.loads((root / "media/manifest.json").read_text())
for item in manifest["files"]:
    file = root / "media" / item["file"]
    if file.stat().st_size != item["bytes"]:
        raise SystemExit(f"Size mismatch: {file.name}")
    if hashlib.sha256(file.read_bytes()).hexdigest() != item["sha256"]:
        raise SystemExit(f"Hash mismatch: {file.name}")
for args in (("--help",), ("--version",), ("versions",)):
    subprocess.run([sys.executable, str(root / "kali_clone.py"), *args], check=True, capture_output=True)
print("Package checks: local links, media hashes, CLI smoke commands — OK")
