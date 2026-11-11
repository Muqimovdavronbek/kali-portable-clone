# UEFI and GRUB

`grub-install` installs a bootloader; it does not create an EFI partition. The final proof is booting the external clone and verifying its root filesystem and files.

## Choose the correct layout

| Layout | Implication |
| --- | --- |
| UEFI with EFI on the selected source disk | EFI is cloned; a removable bootloader may still be needed |
| Legacy without EFI | Requires a separate plan based on real free space and partition table |
| Separate /boot | Mount it after root and before EFI |
| LUKS/LVM/RAID/Btrfs subvolumes | The simple example below is not a complete procedure |
| EFI on another physical disk | A single-disk clone may not boot independently |

The video's new EFI partition and numerical boundaries apply only to its demo disk. Do not copy its partition names or sizes onto a real disk. No generic partitioning/formatting script is provided.

## Existing EFI with an unencrypted ext4 root

Use a separate Live environment with the original disk disconnected. This example assumes `/boot` is inside the clone's root and an existing EFI System Partition is on the external disk. A FAT filesystem alone does not establish EFI partition type.

Inspect first:

```bash
lsblk -o NAME,PATH,SIZE,TYPE,FSTYPE,PARTTYPE,PTTYPE,MOUNTPOINTS,MODEL,SERIAL,TRAN
```

Set ROOT and EFI to the verified clone partitions. This does not create or format a partition:

```bash
ROOT="/dev/CLONE_ROOT_PARTITION"
EFI="/dev/CLONE_EFI_PARTITION"

test -b "$ROOT" && test -b "$EFI" &&
sudo mkdir -p /mnt/kali &&
sudo mount "$ROOT" /mnt/kali &&
sudo mkdir -p /mnt/kali/boot/efi &&
sudo mount "$EFI" /mnt/kali/boot/efi
```

Ensure `/mnt/kali` does not already contain another mounted system. Verify:

```bash
findmnt -R /mnt/kali
sudo cat /mnt/kali/etc/os-release
sudo findmnt --fstab --tab-file /mnt/kali/etc/fstab -o TARGET,SOURCE,FSTYPE
```

Stop if you cannot establish the root/EFI identities or whether separate /boot exists. For the confirmed clone, prepare a chroot:

```bash
sudo mount --rbind /dev /mnt/kali/dev &&
sudo mount --make-rslave /mnt/kali/dev &&
sudo mount --rbind /proc /mnt/kali/proc &&
sudo mount --make-rslave /mnt/kali/proc &&
sudo mount --rbind /sys /mnt/kali/sys &&
sudo mount --make-rslave /mnt/kali/sys &&
sudo mount --rbind /run /mnt/kali/run &&
sudo mount --make-rslave /mnt/kali/run &&
sudo chroot /mnt/kali /bin/bash
```

The following commands run **inside the clone's chroot**. If the EFI GRUB module is missing, with working network/DNS:

```bash
apt-get update
apt-get install --no-install-recommends grub-efi-amd64-bin
```

Install the removable bootloader without modifying firmware NVRAM:

```bash
grub-install --target=x86_64-efi --boot-directory=/boot --efi-directory=/boot/efi --removable --no-nvram
```

Only after success:

```bash
mkdir -p /etc/initramfs-tools/conf.d
printf 'MODULES=most\n' > /etc/initramfs-tools/conf.d/zz-portable-usb
update-initramfs -u -k all
update-grub
ls -lh /boot/efi/EFI/BOOT/BOOTX64.EFI
exit
```

`MODULES=most` broadens initramfs driver inclusion; it does not guarantee every hardware combination. Running update-grub in the Live environment itself would update the wrong system.

Back in the Live terminal:

```bash
sync
sudo umount -R /mnt/kali
```

Do not override failures with `--force`. If a new EFI partition was created separately, the clone's fstab also needs the correct UUID; this example does not automate that step.
