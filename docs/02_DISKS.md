# Identify the three disks

| Role | Purpose | Data handling |
| --- | --- | --- |
| Source disk | Existing Kali installation and files | Read as the cloning source |
| External target disk | Destination for the complete installation | All existing target data is erased |
| Clonezilla boot USB | Starts the separate Live environment | ISO writing erases this USB |

Use model, serial, capacity and transport to identify disks. Device names can change between Kali and Clonezilla; do not rely on a name alone.

```bash
lsblk -o NAME,PATH,SIZE,TYPE,FSTYPE,MOUNTPOINTS,MODEL,SERIAL,TRAN
findmnt -no SOURCE,FSTYPE /
```

Select whole disks rather than individual partitions for a complete disk clone. Confirm that the target has sufficient capacity and compatible logical sector size. Mounted filesystems and active swap must not be written over.

The boot USB and clone target are separate devices. Back up any data you need from both before proceeding.

A separate physical disk holding `/home`, projects or EFI files is not automatically included in a clone of the selected source disk.

[Prepare the boot USB](03_FLASH.md)
