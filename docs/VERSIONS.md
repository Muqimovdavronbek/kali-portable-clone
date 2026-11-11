# Versions and requirements

| Component | Requirement |
| --- | --- |
| Helper | 1.0.0 |
| Python | 3.10+ |
| Architecture | Intel/AMD x86_64 / amd64 |
| Disk inspection | Distribution util-linux: lsblk and findmnt |
| ISO write | GNU dd and Python SHA-256 validation |
| Cloning environment | Compatible Clonezilla Live amd64 image |
| UEFI repair | Suitable GRUB EFI modules in the clone |

Use your installed system's actual versions rather than assuming the demonstration used the same environment.

```bash
python3 kali_clone.py versions
uname -r
cat /etc/os-release
```

A full system upgrade is not a prerequisite for making a backup. Live-environment menus and versions may differ. The existing demonstration and helper tests do not certify every release/hardware combination.
