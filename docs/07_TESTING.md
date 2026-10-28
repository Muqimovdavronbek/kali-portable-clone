# Tekshiruv holati

Sana: **2026-10-28**. Yordamchi versiyasi: **1.0.0**.

| Qism | Dalil / holat |
| --- | --- |
| Python xavfsizlik tekshiruvlari | 28 ta avtomatik test o‘tdi; sintetik qurilmalar va mock yozish |
| Python sintaksisi | Python 3.12.14 bilan compile tekshirildi |
| CLI `--help`, `--version`, `versions` | Paket tekshiruviga kiritilgan |
| Installer | Izolyatsiyalangan HOME ichida o‘rnatish/o‘chirish va wrapper tekshirildi; UID sharti mock qilingan |
| `doctor` smoke tekshiruvi | Mahalliy konteynerda JSON chiqishi tekshirildi; foydalanuvchining kompyuteri emas |
| Mavjud MP4 | H.264 video + AAC ovoz + subtitr; 1920×1080, taxminan 462.74 soniya |
| Videodagi amaliy namoyish | Virtual kompyuter, demo disklar; haqiqiy Kali/Clonezilla interfeyslari |
| Sizning hozirgi diskingiz | Hali ko‘rilmagan va klonlanmagan |
| Barcha haqiqiy kompyuterlarda USB boot | Sinov o‘tkazilmagan; universal kafolat yo‘q |
| Clonezilla 3.3.3-37 bilan yangi to‘liq VM kloni | Ushbu jamlanma tayyorlanishida qayta bajarilmagan |

Testlar hech qaysi haqiqiy blok qurilmasiga yozmaydi. Ular ayniqsa noto‘g‘ri
disk, band root/home/swap, kichik sig‘im, 512/4096 sektor mos kelmasligi,
noto‘g‘ri SHA256, quvur orqali tasdiq, tasdiq paytida disk/ISO almashishi va
standart dry run holatlarini tekshiradi. Ijobiy yozish testi ham `dd` ni mock qiladi.

## O‘zingiz tekshirish

```bash
python3 -m unittest discover -s tests -v
python3 -m py_compile kali_clone.py install.py uninstall.py
python3 tools/check_package.py
```

Mavjud video loyihadagi avvalgi namoyish yozuvidir. Yangi yordamchi dastur
videodagi xom buyruqlar ustiga tekshiruvlarni qo‘shadi; u videoda ko‘rsatilgan
interfeysning bir qismi deb taqdim qilinmaydi. VM’da ko‘ringan muvaffaqiyatni
sizning kompyuteringizdagi sinov bilan tenglashtirmang.

## Haqiqiy yakuniy qabul mezonlari

1. Nishon disk identifikatorlari va sig‘imi tasdiqlangan.
2. Clonezilla xatosiz yakunlangan.
3. Asl disk ulanmagan holda tashqi nusxadan Kali ochilgan.
4. Root tashqi diskka tegishli, eski fayllar/dasturlar ochiladi.
5. Yangi fayl qayta yuklashdan keyin ham saqlangan.
6. Wi-Fi, grafik muhit va kerakli dasturlar foydalaniladigan har bir kompyuterda tekshirilgan.
