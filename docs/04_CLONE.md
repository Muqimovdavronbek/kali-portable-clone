# Butun diskni klonlash

Muhim fayllarni yana bir mustaqil joyga zaxiralang. Klonlashda noto‘g‘ri nishon
tanlash qaytarib bo‘lmaydigan yo‘qotishga olib kelishi mumkin.

Hozirgi Kali ichida disklar aniqlangach, o‘qish rejimida reja ko‘rish mumkin:

```bash
python3 kali_clone.py plan --source /dev/MANBA_DISKI --target /dev/TASHQI_DISK
```

Nomlarni tekshirilgan butun disklar bilan almashtiring. Yordamchi hajm,
mantiqiy sektor mosligi, nishon USB ekanini va u band emasligini tekshiradi.
Reja klonlashni boshlamaydi. Rejada ham serial/hajm/modelni yozib oling.

## Clonezilla Live

Hozirgi Kali’dan chiqing va alohida Clonezilla Live fleshkasidan yuklaning.
Asosiy Kali ishlayotgan diskdan ishlayotgan holda uning xom nusxasini olmang.

```text
English
Keep default keyboard layout
Start Clonezilla
device-device
Beginner
disk_to_local_disk
```

| Oyna | Tanlov |
| --- | --- |
| Source | Kali joylashgan butun ichki disk |
| Target | Nusxa uchun tashqi butun USB disk |
| Partition table | Videodagi kabi o‘lchamni saqlash uchun `-k0` |
| Yakun | Poweroff |

**Target diskdagi barcha ma’lumotlar o‘chadi.** Tasdiqlarni o‘qib, yo‘nalish
va identifikatorlarni tekshiring. Fayl tizimi xatosi chiqsa majburlab davom etmang.
USB kabeli va elektr quvvatini uzmang. Xatosiz yakunlanganlik xabarini kuting.

![Manba tanlash](../media/02-source.jpg)
![Nishon tanlash](../media/03-target.jpg)
![Demo klonlash yakuni](../media/04-clone-complete.jpg)

`-k0` bilan kattaroq diskning ortiqcha joyi bo‘sh qolishi mumkin. Uni keyin
alohida reja bilan kengaytirish mumkin; ushbu yordamchi bo‘limlarni o‘zi kengaytirmaydi.

Tanlangan diskning bo‘limlari ko‘chadi. `/home` yoki loyihalar boshqa jismoniy
diskda bo‘lsa, ular uchun alohida nusxa zarur. Bulutda faqat onlayn turgan
fayllar yoki faqat firmware’da saqlangan sozlamalar disk kloni bilan ko‘chmaydi.

Keyin [UEFI](05_UEFI.md) va [birinchi sinov](06_COMPATIBILITY.md) qismini bajaring.
Rasmiy ko‘rsatma: [Clonezilla disk-to-disk](https://clonezilla.org/show-live-doc-content.php?topic=clonezilla-live%2Fdoc%2F03_Disk_to_disk_clone).
