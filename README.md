# Kali Portable Clone

**A guided toolkit for moving an existing Kali installation to an external USB disk.**

![Disk roles](media/disk-map.svg)

**Version 1.0.0 · Linux x86_64**

## What it does

- Inspect disks, partitions, boot mode and installed tool versions.
- Produce a source-to-target cloning plan.
- Write a verified Clonezilla ISO to a dedicated boot USB after explicit confirmation.
- Guide the Clonezilla disk-to-disk workflow and UEFI recovery.

The Python helper does not perform hidden cloning or automatic formatting. The actual system clone is made in Clonezilla Live.

## Quick start

Use Linux with Python 3.10+, util-linux and GNU coreutils.

```bash
git clone https://github.com/Muqimovdavronbek/kali-portable-clone.git
cd kali-portable-clone
python3 kali_clone.py --version
python3 kali_clone.py doctor
python3 kali_clone.py versions
```

Optional user installation:

```bash
python3 install.py
"$HOME/.local/bin/kali-clone" doctor
```

Inspection commands do not write to disks. Inspect their output before sharing it, since disk serials and local paths may be included.

## Workflow

1. [Install the helper](docs/01_INSTALL.md).
2. [Identify the three disks](docs/02_DISKS.md).
3. [Prepare the Clonezilla boot USB](docs/03_FLASH.md).
4. [Clone the complete source disk](docs/04_CLONE.md).
5. [Handle UEFI/GRUB if needed](docs/05_UEFI.md).
6. [Test on another computer](docs/06_COMPATIBILITY.md).

**Cloning erases the selected target disk.** Confirm source and target identities. An initial clone-boot test should be performed without the original disk connected because UUIDs may be duplicated.

## Video

[Watch the existing demonstration](media/Kali_real_monitor_video.mp4) · [Chapters](media/README.md)

![Disk inspection demo](media/01-disks.jpg)
![Clonezilla source disk demo](media/02-source.jpg)
![Booted clone demo](media/06-booted-clone.jpg)

The video shows a virtual-machine demonstration, not validation on your own disks or every physical computer.

## Validation

```bash
python3 -m unittest discover -s tests -v
```

[Validation scope](docs/07_TESTING.md) · [Version requirements](docs/VERSIONS.md)

Compatibility depends on architecture, boot mode, firmware and drivers. Separate physical disks are not automatically included in a single-disk clone.

## License

Original helper code: [MIT](LICENSE). External tools retain their [license and authorship notices](THIRD_PARTY.md).
