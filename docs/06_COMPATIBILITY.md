# Boshqa kompyuterda ochish

Klonlash tugagach kompyuterni to‘liq o‘chiring. Birinchi sinovni **asl disk
ulanmagan** boshqa Intel/AMD x86_64 kompyuterda bajaring. Tashqi diskni ulang,
Boot Menu’dan uni tanlang. Boot Menu tugmasi ishlab chiqaruvchiga bog‘liq.

Clonezilla fayl tizimi UUID’larini saqlashi mumkin. Asl disk bilan klonni
bir kompyuterga birga ulab yuklanish noto‘g‘ri root/home/swap tanlanishiga olib
kelishi mumkin. Faqat Boot Menu’da USB tanlash bu muammoni o‘zidan o‘zi hal qilmaydi.
Ikkalasini birga ishlatish kerak bo‘lsa, identifikatorlar, fstab, crypttab,
GRUB va initramfs alohida muvofiqlashtiriladi; tasodifiy UUID o‘zgartirish yetarli emas.

Kali uchun Secure Boot bo‘yicha rasmiy o‘rnatish qo‘llanmasiga amal qiling.
Secure Boot yoqilgan kompyuterda Kali yuklanmasligi mumkin. Clonezilla Live’ning
o‘zi Secure Boot bilan yuklangani Kali nusxasi ham yuklanishini anglatmaydi.
Tashkilot/ishxona kompyuterida firmware o‘zgarishlari uning administratoriga bog‘liq.

## Ochilgach dalilni ko‘rish

```bash
findmnt -no SOURCE,FSTYPE /
lsblk -o NAME,PATH,SIZE,TYPE,FSTYPE,MOUNTPOINTS,MODEL,SERIAL,TRAN
```

Root joylashgan bo‘limning ota diski haqiqatan sizning tashqi USB diskingiz
ekanini tekshiring. `/dev/sda1` degan nomning o‘zi USB ekanini isbotlamaydi.
Oldindan mavjud bo‘lgan sinov fayli, GNOME/VS Code extensionlari, asosiy
dasturlar va bir loyihangizni ochib tekshiring. Yangi fayl yarating, to‘g‘ri
o‘chirib qayta yuklang va u saqlanganini ko‘ring.

| Holat | Tekshiruv / keyingi qadam |
| --- | --- |
| Boot Menu’da disk yo‘q | USB boot ruxsati, kabel, boshqa port, UEFI/Legacy mosligi |
| GRUB prompt yoki rescue | Klonning `/boot`, EFI va GRUB konfiguratsiyasi |
| Root topilmaydi | UUID, initramfs ichidagi USB/storage modullari, kabel/quvvat |
| Wi-Fi ishlamaydi | Qurilma modeli va aynan unga mos firmware/drayver |
| Grafik ekran ochilmaydi | Boshqa kompyuterning GPU drayveri va ekran rejimi |
| Sekin ishlaydi | USB 2.0/3.x, HDD/SSD, enclosure va kabel tezligi |
| Tashqi diskda ortiqcha joy ko‘rinmaydi | `-k0` eski bo‘lim o‘lchamlarini saqlagan bo‘lishi mumkin |
| `/home` yo‘q | U boshqa jismoniy diskda bo‘lganmi, fstab qayerga qarayapti? |

Apple Silicon/ARM kompyuter Intel/AMD x86_64 klonini oddiy USB boot orqali
ishga tushirmaydi. Intel Mac’larda ham alohida boot/drayver cheklovlari bo‘lishi mumkin.
Firmware yoki qurilma ichida saqlangan sozlamalar disk klonining tarkibiga kirmaydi.

Tashqi tizim odatiy o‘rnatilgan Kali sifatida ishlaydi: undagi yangilanish va
fayllar diskda saqlanadi. Biroq USB ishlayotganida kabelni tortib olish
fayl tizimini buzishi mumkin; avval tizimni to‘liq o‘chiring.

Manbalar: [Clonezilla UUID eslatmasi](https://clonezilla.org/fine-print-live-doc.php?path=.%2Fclonezilla-live%2Fdoc%2F03_Disk_to_disk_clone%2F10-clone-finishes.doc),
[Kali o‘rnatish](https://www.kali.org/docs/installation/hard-disk-install/).
