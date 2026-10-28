#!/usr/bin/env python3
"""Build reproducible media metadata; ffprobe is needed only by maintainers."""
import hashlib
import json
from pathlib import Path
import subprocess

root = Path(__file__).resolve().parents[1] / "media"
files = []
for file in sorted(root.iterdir()):
    if file.suffix.lower() not in (".mp4", ".jpg", ".svg", ".srt", ".vtt"):
        continue
    item = {"file": file.name, "bytes": file.stat().st_size,
            "sha256": hashlib.sha256(file.read_bytes()).hexdigest()}
    if file.suffix.lower() == ".mp4":
        item["ffprobe"] = json.loads(subprocess.check_output([
            "ffprobe", "-v", "error", "-show_entries",
            "format=duration:stream=codec_name,width,height,codec_type", "-of", "json", str(file)], text=True))
    files.append(item)
(root / "manifest.json").write_text(json.dumps({"created": "2026-10-28", "files": files}, indent=2) + "\n")
print(f"Media manifest: {len(files)} files")
