# UEFI / GRUB

`grub-install` yuklagichni o‘rnatadi; uning o‘zi yangi EFI bo‘limi yaratmaydi.
EFI yuklash faylining mavjudligi butun Kali boshqa kompyuterda to‘liq ishlashini
isbotlamaydi. Yakuniy mezon — tashqi diskdan yuklanib, root va fayllarni tekshirish.

## Qaysi holat sizniki?

| Tuzilma | Yo‘l |
| --- | --- |
| UEFI Kali, EFI bo‘limi shu manba diskda | EFI bo‘limi klonga kiradi; removable yuklagich kerak bo‘lishi mumkin |
| Legacy Kali, EFI yo‘q | Bo‘sh joy va bo‘lim jadvali asosida alohida reja kerak |
| Alohida `/boot` | Uni root’dan keyin, EFI’dan oldin to‘g‘ri joyga ulash kerak |
| LUKS/LVM/RAID/Btrfs subvolume | Quyidagi oddiy mount ketma-ketligi tayyor yechim emas |
| EFI boshqa jismoniy diskda | Butun bitta Kali diski kloni mustaqil yuklash uchun yetmasligi mumkin |

Videoda Legacy demo diskidan keyin bo‘sh joyga EFI qo‘shiladi. Uning
`127GiB` kabi chegaralari hamda `vdb2` nomi **faqat o‘sha demo tuzilmasiga mos**.
Repo tayyor `mkpart`, `mkfs` yoki disk jadvalini almashtirish skriptini bermaydi.
Haqiqiy bo‘sh joy, bo‘limlar va GPT/MBR ko‘rilgach chegaralar aniqlanadi.

## Mavjud EFI + oddiy ext4 root uchun qo‘lda namuna

Shartlar: asl manba disk ulanmagan, alohida Live muhit ochilgan, tanlangan
root — klonning shifrlanmagan ext4 bo‘limi, `/boot` root ichida, EFI bo‘limi
shu tashqi diskda va uning turi haqiqatan **EFI System Partition**. Faqat
`FSTYPE=vfat` ko‘rinishi EFI turi ekanini o‘zidan o‘zi isbotlamaydi.

Avval ko‘ring:

```bash
lsblk -o NAME,PATH,SIZE,TYPE,FSTYPE,PARTTYPE,PTTYPE,MOUNTPOINTS,MODEL,SERIAL,TRAN
```

`ROOT` va `EFI` ni tekshirilgan KLON bo‘limlari bilan almashtiring. Bu namuna
yangi EFI yaratmaydi va hech bir bo‘limni formatlamaydi.

```bash
ROOT="/dev/KLON_ROOT_BOLIMI"
EFI="/dev/KLON_EFI_BOLIMI"

test -b "$ROOT" && test -b "$EFI" &&
sudo mkdir -p /mnt/kali &&
sudo mount "$ROOT" /mnt/kali &&
sudo mkdir -p /mnt/kali/boot/efi &&
sudo mount "$EFI" /mnt/kali/boot/efi
```

`/mnt/kali` oldindan boshqa tizimga ulangan bo‘lmasin. Natijani tekshiring:

```bash
findmnt -R /mnt/kali
sudo cat /mnt/kali/etc/os-release
sudo findmnt --fstab --tab-file /mnt/kali/etc/fstab -o TARGET,SOURCE,FSTYPE
```

Qaysi root/EFI ulanganini yoki alohida `/boot` bor-yo‘qligini tasdiqlay olmasangiz
shu yerda to‘xtang. To‘g‘ri tizim bo‘lsa chroot uchun muhitni ulang:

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

**Quyidagi buyruqlar faqat KLON ichidagi chroot terminalida bajariladi.**
`/usr/lib/grub/x86_64-efi/modinfo.sh` bo‘lmasa, tarmoq/DNS ishlayotgan chroot ichida:

```bash
apt-get update
apt-get install --no-install-recommends grub-efi-amd64-bin
```

So‘ng:

```bash
grub-install --target=x86_64-efi --boot-directory=/boot --efi-directory=/boot/efi --removable --no-nvram
```

Xatosiz tugagan bo‘lsa:

```bash
mkdir -p /etc/initramfs-tools/conf.d
printf 'MODULES=most\n' > /etc/initramfs-tools/conf.d/zz-portable-usb
update-initramfs -u -k all
update-grub
ls -lh /boot/efi/EFI/BOOT/BOOTX64.EFI
exit
```

`MODULES=most` boshqa disk boshqaruvchilari/USB uchun initramfs’ni kengroq
tayyorlashga yordam beradi; barcha apparatlarda ishlash kafolati bermaydi.
`update-grub` ni Live tizimning o‘zida bajarish klonning menyusini yangilamaydi;
shu sabab bu amallar chroot ichida ko‘rsatilgan.

Live terminaliga qaytgach:

```bash
sync
sudo umount -R /mnt/kali
```

Xato chiqsa `--force` bilan bosib o‘tmang. Ayniqsa root, EFI yoki GRUB moduliga
oid xatolarni tekshiring. Yangi EFI yaratilgan tizimlarda `/etc/fstab` ham uning
UUID’iga moslanishi kerak; yuqoridagi namuna buni avtomatik bajarmaydi.

Rasmiy manbalar: [GNU GRUB o‘rnatish](https://www.gnu.org/software/grub/manual/grub/html_node/Installing-GRUB-using-grub_002dinstall.html),
[Kali tashqi disk qo‘llanmasi](https://www.kali.org/docs/usb/usb-standalone-encrypted/).
