# Prepare the Clonezilla boot USB

Obtain the required amd64 Clonezilla ISO and its trusted published SHA-256 value. A checksum calculated only from the downloaded file is not an independent authenticity check.

Back up the USB's files. Unmount its partitions and deactivate any swap on it. The helper does not force-unmount devices.

Set these task-specific values to your verified files and device:

```bash
CLONE_ISO="$HOME/Downloads/clonezilla-live-amd64.iso"
CLONE_USB="/dev/disk/by-id/usb-YOUR_VERIFIED_DEVICE_ID"
CLONE_SHA256="THE_TRUSTED_64_CHARACTER_SHA256"
```

Inspect the dry run:

```bash
python3 kali_clone.py flash --iso "$CLONE_ISO" --device "$CLONE_USB" --sha256 "$CLONE_SHA256"
```

A valid ISO hash, whole USB disk, sufficient capacity and unmounted partitions are required. No data is written without `--write`.

After verifying model and serial:

```bash
sudo python3 kali_clone.py flash --iso "$CLONE_ISO" --device "$CLONE_USB" --sha256 "$CLONE_SHA256" --write
```

Type the exact displayed `ERASE ...` confirmation. Piped confirmation and `--yes` are not supported. Device/ISO changes or remounting cause the operation to stop.

**Writing erases this USB.** Preparing the boot USB is separate from cloning the Kali source disk.

After a successful write, shut down and select the USB in the boot menu. If it fails, inspect the ISO integrity, USB port, firmware boot support and UEFI/Legacy mode.

[Clone the source disk](04_CLONE.md)
