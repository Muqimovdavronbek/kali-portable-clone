# First boot and hardware compatibility

Shut down after cloning. Perform the first test on another Intel/AMD x86_64 computer with the original disk disconnected. Select the external drive in the firmware boot menu.

Clonezilla may preserve filesystem UUIDs. Connecting both original and clone can cause the wrong root, home or swap to be selected. Choosing USB in the boot menu alone does not solve duplicate identifiers. Using both together requires coordinated fstab, crypttab, GRUB and initramfs changes.

Firmware/Secure Boot requirements must match the installed Kali system. Booting Clonezilla itself does not establish that the clone will boot. Managed firmware changes belong to the device administrator.

## Verify the booted system

```bash
findmnt -no SOURCE,FSTYPE /
lsblk -o NAME,PATH,SIZE,TYPE,FSTYPE,MOUNTPOINTS,MODEL,SERIAL,TRAN
```

Confirm the root partition's parent is the external USB disk. A name such as /dev/sda1 is insufficient. Open known files, extensions and projects. Create a test file, shut down correctly, boot again and verify persistence.

| Symptom | Inspect |
| --- | --- |
| No disk in boot menu | USB boot policy, cable, port, firmware mode |
| GRUB prompt/rescue | Clone /boot, EFI and GRUB configuration |
| Root unavailable | UUIDs, initramfs storage/USB modules, cable/power |
| Wi-Fi unavailable | Hardware-specific firmware and driver |
| No graphical desktop | GPU driver and display mode |
| Slow operation | USB generation, enclosure, cable and disk |
| Extra capacity unavailable | Original partition sizes retained by -k0 |
| Missing /home | Separate physical disk or fstab mapping |

An x86_64 clone does not boot directly on Apple Silicon/ARM. Intel Macs may have additional firmware/driver limits. Firmware/device-internal settings are not part of a disk clone.

Shut the system down before unplugging its running USB disk.
