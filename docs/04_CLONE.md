# Clone the complete disk

Back up important files independently. A mistaken target selection causes irreversible data loss.

Inspect the plan using verified whole-disk paths:

```bash
python3 kali_clone.py plan --source /dev/VERIFIED_SOURCE_DISK --target /dev/VERIFIED_EXTERNAL_DISK
```

The plan checks capacity, sector compatibility, USB target status and whether devices are busy. It does not start cloning. Record model, serial and capacity.

## Clonezilla Live

Shut down the installed Kali system and boot a separate Clonezilla Live environment. Do not raw-clone a mounted running source system.

```text
English
Keep default keyboard layout
Start Clonezilla
device-device
Beginner
disk_to_local_disk
```

| Selection | Value |
| --- | --- |
| Source | Whole disk containing the existing Kali system |
| Target | Whole external USB disk for the clone |
| Partition table | `-k0` to retain original sizes, as in the demo |
| Finish | Poweroff |

**All target data is erased.** Verify identifiers and direction at each confirmation. Do not force filesystem failures or disconnect power/cables during copying.

![Source selection](../media/02-source.jpg)
![Target selection](../media/03-target.jpg)
![Demo completion](../media/04-clone-complete.jpg)

With `-k0`, extra capacity on a larger target can remain unallocated. The helper does not automatically expand partitions. Separate physical disks and cloud-only files are not included.

Continue with [UEFI](05_UEFI.md) and the [first boot test](06_COMPATIBILITY.md).
