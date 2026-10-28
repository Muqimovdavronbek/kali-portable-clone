# Uchta qurilmani aniqlash

| Vazifa | Nima uchun kerak | Ma’lumot o‘chadimi? |
| --- | --- | --- |
| Ichki manba disk | Hozirgi Kali, fayllar va sozlamalar | To‘g‘ri yo‘nalishda o‘qiladi |
| Tashqi USB SSD/HDD | Ishlaydigan Kali nusxasi | Ha, butun nishon disk |
| Alohida fleshka | Clonezilla Live’ni yuklash | Ha, ISO yozilganda |

Tashqi disk oddiy klonlashda manba diskning **umumiy bayt hajmidan kam bo‘lmasin**.
Ikki disk yorlig‘ida bir xil “500 GB” yozilgan bo‘lsa ham aniq sig‘imlarni
solishtiring. 4 GB fleshka faqat tanlangan Clonezilla tasviri sig‘sa, yordamchi
yuklash qurilmasi bo‘la oladi; u sizning katta Kali diskingiz o‘rnini bosa olmaydi.

```bash
lsblk -e7 -o NAME,PATH,SIZE,TYPE,FSTYPE,PTTYPE,MOUNTPOINTS,MODEL,SERIAL,TRAN
lsblk -b -d -e7 -o NAME,SIZE,MODEL,SERIAL,TRAN
findmnt -no SOURCE,FSTYPE /
findmnt --fstab -o TARGET,SOURCE,FSTYPE
```

```bash
if [ -d /sys/firmware/efi ]; then
    echo UEFI
else
    echo Legacy
fi
```

`TYPE=disk` — butun disk; `TYPE=part` — uning bo‘limi. `/dev/nvme0n1p2`
va `/dev/sdb1` bo‘limdir. Butun diskni ko‘chirishda manba sifatida tegishli
`/dev/nvme0n1` yoki `/dev/sdb` tanlanadi. Bular misol, tayyor sizning nomlaringiz emas.

`findmnt /` natijasida `/dev/mapper/...` chiqsa, LVM/shifrlash qatlami bo‘lishi
mumkin; uni butun jismoniy disk deb tanlamang. `lsblk` daraxtidan ota diskni ko‘ring.

Diskning USB kabelini ulashdan oldin va keyin ro‘yxatni solishtirish yordam beradi.
Model, serial va hajmni yozib oling. `/dev/sda` kabi nomlar qayta yuklashda
o‘zgarishi mumkin. USB `by-id` havolalarini ko‘rish:

```bash
ls -l /dev/disk/by-id/usb-*
```

Repo ichidagi barcha suratlar va testlar **DEMO** qurilmalarga tegishli.
Haqiqiy disk bo‘limlarini yaratish/o‘chirish uchun demo raqamlarini ishlatmang.
