# Install

Requirements: Linux, Python 3.10+, util-linux (`lsblk`, `findmnt`) and GNU coreutils (`dd`). There are no pip dependencies. Raw disk writing from Windows/macOS is not supported by this helper.

```bash
python3 --version
lsblk --version
dd --version
```

On Kali/Debian, install missing dependencies with `sudo apt install python3 util-linux coreutils`.

## Download and inspect

Extract **Code → Download ZIP** or clone the repository, then run from its root:

```bash
python3 kali_clone.py --version
python3 kali_clone.py doctor
python3 install.py
"$HOME/.local/bin/kali-clone" --version
```

Run the installer without sudo. Files normally go under `~/.local/share/kali-portable-clone/`, with a launcher in `~/.local/bin/`. Custom `XDG_DATA_HOME` is respected. PATH is not changed.

If the short command is unavailable, use its full path. Update by running `python3 install.py` from a new source checkout.

Uninstall with `python3 uninstall.py`. It removes the helper, not your disks or personal data.

Clonezilla/Kali ISO files are not bundled. Continue with [boot USB preparation](03_FLASH.md).
