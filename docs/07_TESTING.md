# Recorded validation

Earlier report date: 2026-10-28. Helper version: 1.0.0.

| Area | Recorded result |
| --- | --- |
| Safety unit tests | 28 passed with synthetic devices and mocked writes |
| Syntax | Compiled with Python 3.12.14 |
| CLI | Help, version and version-inspection commands checked |
| Installer | Install/remove/wrapper checks in an isolated home |
| Doctor | Container JSON smoke test |
| Video | Existing VM demonstration with real Kali/Clonezilla interfaces and demo disks |
| User's current disk | Not inspected or cloned |
| Universal physical USB boot | Not tested |

No test writes to a real block device. Cases include busy disks, capacity, sector mismatch, invalid hashes, noninteractive confirmation and device/ISO changes during confirmation.

## Run checks

```bash
python3 -m unittest discover -s tests -v
python3 -m py_compile kali_clone.py install.py uninstall.py
python3 tools/check_package.py
```

The existing video predates the helper's additional write checks. VM success is not a native hardware test.

## Acceptance criteria

1. Source/target identifiers and capacities verified.
2. Clonezilla completed without errors.
3. External clone booted with the original disconnected.
4. Root belongs to the external disk and known files open.
5. A new file survives a clean reboot.
6. Network, graphics and required applications work on each intended computer.
