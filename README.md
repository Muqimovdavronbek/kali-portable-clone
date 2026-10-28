# Kali Portable Clone

**Dava Developer · v1.0.0 · O‘zbekcha qo‘llanma va yordamchi dastur**

Hozirgi Kali tizimini dasturlar, GNOME/VS Code extensionlari, sozlamalar va
fayllar bilan tashqi USB diskka ko‘chirish uchun to‘liq jamlanma.
Tashqi diskdan USB boot’ni qo‘llaydigan mos Intel/AMD x86_64 kompyuterda yuklanasiz.

![Disklar vazifasi](media/disk-map.svg)

## Ishlaydimi?

Clonezilla bilan butun diskni ko‘chirish amaliy usul. [Videoda](media/Kali_real_monitor_video.mp4)
virtual kompyuterdagi haqiqiy Kali va Clonezilla oynalari, nusxalash va nusxadan
UEFI orqali yuklanish ko‘rsatilgan. Demo disklar ishlatilgan.

**Sizning diskingiz va boshqa haqiqiy kompyuterlarda bu jamlanma hali sinalmagan.**
Barcha kompyuterlarda 100% ishlash kafolati berilmaydi. Disk tuzilmasi, arxitektura,
USB boot, UEFI/Legacy va qurilma drayverlari mos bo‘lishi kerak.
[Tekshiruv holati](docs/07_TESTING.md) va [moslik](docs/06_COMPATIBILITY.md) bilan tanishing.

Yordamchi `doctor` bilan tekshiradi, `plan` bilan reja tuzadi va `flash` bilan
Clonezilla ISO’ni fleshkaga yozadi. **Tizimni klonlash Clonezilla Live menyusida
bajariladi. Yordamchi yashirin klonlash yoki avtomatik formatlash bajarmaydi.**

## Boshlash

GitHub’da hisobingizga kiring → **Code → Download ZIP** → arxivni oching.
Terminalni ochilgan `kali-portable-clone-main` papkasida ishga tushiring.

```bash
python3 --version
python3 kali_clone.py --version
python3 kali_clone.py doctor
```

Faqat ko‘rish uchun ushbu buyruqlar sudo talab qilmaydi va diskka yozmaydi.
`doctor` hisobotingizda disk seriallari va lokal manzillar bor: uni ommaviy
repozitoriyga qo‘shishdan oldin shaxsiy qismlarni olib tashlang.

Buyruqni kompyuteringizga o‘rnatish:

```bash
python3 install.py
"$HOME/.local/bin/kali-clone" doctor
```

O‘rnatish internetga chiqmaydi, xizmat qo‘shmaydi va foydalanuvchining
`~/.local/` papkasidan foydalanadi. Batafsil: [o‘rnatish](docs/01_INSTALL.md).

## Ketma-ket yo‘riqnoma

1. [O‘rnatish va ishga tushirish](docs/01_INSTALL.md)
2. [Uchta diskni aniqlash](docs/02_DISKS.md)
3. [Clonezilla fleshkasini tayyorlash](docs/03_FLASH.md)
4. [Butun diskni klonlash](docs/04_CLONE.md)
5. [UEFI / GRUB va mavjud EFI bo‘limi](docs/05_UEFI.md)
6. [Boshqa kompyuterda sinash va muammolar](docs/06_COMPATIBILITY.md)
7. [Nima tekshirilgan, nima hali sinalmagan](docs/07_TESTING.md)
8. [Versiyalar](docs/VERSIONS.md) · [manbalar](docs/SOURCES.md)

## Kodlar

```bash
# O‘qish: disklar, bo‘limlar, boot rejimi va o‘rnatilgan versiyalar
python3 kali_clone.py doctor
python3 kali_clone.py versions

# Faqat reja. NOMLARNI haqiqiy tekshirilgan butun disklar bilan almashtiring.
python3 kali_clone.py plan --source /dev/MANBA_DISKI --target /dev/TASHQI_DISK

# Dastur tekshiruvlari: haqiqiy diskka yozmaydi
python3 -m unittest discover -s tests -v
```

ISO yozish uchun [03_FLASH.md](docs/03_FLASH.md) dagi SHA256 va interaktiv tasdiq
bosqichlarini bajaring. `--write` berilmasa `flash` ham faqat rejani ko‘rsatadi.

## Video va rasmlar

- [O‘zbekcha ovozli MP4 — 7 daqiqa 43 soniya](media/Kali_real_monitor_video.mp4)
- [O‘zbekcha subtitr — SRT](media/Kali_real_monitor_video.srt)
- [O‘zbekcha subtitr — VTT](media/Kali_real_monitor_video.vtt)
- [Videodagi bo‘limlar va muhim izohlar](media/README.md)

![Disklarni tekshirish — demo](media/01-disks.jpg)
![Clonezilla — manba disk, demo](media/02-source.jpg)
![Clonezilla — nishon disk, demo](media/03-target.jpg)
![Nusxadan yuklangan Kali — demo](media/06-booted-clone.jpg)

**Manba → nishon yo‘nalishini adashtirmang. Nishon diskdagi barcha ma’lumotlar
o‘chadi.** Asl disk va klonda bir xil UUID qoladi; birinchi sinovni asl disk
ulanmagan kompyuterda bajaring. Alohida jismoniy diskdagi `/home` yoki loyiha
fayllari tanlangan bitta disk kloniga o‘zidan o‘zi kirmaydi.

Original yordamchi kod: [MIT litsenziya](LICENSE). Tashqi dasturlar va videodagi
interfeyslar haqida: [THIRD_PARTY.md](THIRD_PARTY.md).
