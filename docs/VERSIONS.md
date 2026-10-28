# Versiyalar va talablar

Rasmiy sahifalar tekshirilgan sana: **2026-10-28**. Bu jadval “hammasi shu
versiyalarda to‘liq sinalgan” degani emas; holatlar alohida ko‘rsatilgan.

| Qism | Versiya / talab | Holat |
| --- | --- | --- |
| Kali Portable Clone yordamchisi | 1.0.0 | Ushbu repo kodi |
| Python | 3.10+ | Sintaksis minimumi; avtomatik testlar 3.12.14 da bajarildi |
| Kali | O‘zingizning mavjud o‘rnatilgan tizimingiz | Klonlash uchun qayta o‘rnatish shart emas |
| Kali rasmiy point release | 2026.3, 2026-10-26 e’lon qilingan | Manba bilan tekshirilgan, ushbu kompyuterda klonlanmagan |
| Clonezilla Live stable | 3.3.3-37, amd64 | Rasmiy yuklash/release notes bilan tekshirilgan |
| Clonezilla alternativ | 20260913-resolute, amd64 | Rasmiy alternativ branch; alohida to‘liq sinov yo‘q |
| Clonezilla videodagi demo | 3.2.2 oilasi | Subtitrda qayd qilingan; aniq patch qiymati tasdiqlanmagan |
| util-linux | Kali/Debian o‘rnatgan `lsblk`, `findmnt` | Yordamchi zarur ustunlarni aniq so‘raydi; yetishmasa xato bilan to‘xtaydi |
| GNU coreutils | Distributivdagi `dd`, SHA256 uchun Python stdlib | `dd` faqat tasdiqlangan `flash --write` da ishlatiladi |
| GRUB EFI | Klondagi `grub-efi-amd64-bin` | UEFI bosqichi uchun, kerak bo‘lsa chroot ichida o‘rnatiladi |
| Arxitektura | Intel/AMD x86_64 / amd64 | ARM/Apple Silicon uchun shu klon mos emas |

Clonezilla stable release notes bu tasvir uchun kernel **7.1.13-1** va
Partclone **0.3.50** ni ko‘rsatadi. Bu qiymatlar mavjud Kali kernelini almashtirish
talabi emas — ular Live muhit tarkibiga tegishli.

Mahalliy haqiqiy versiyalarni ko‘rish:

```bash
python3 kali_clone.py versions
uname -r
cat /etc/os-release
```

Ko‘chirish oldidan majburiy `apt full-upgrade` qilinmaydi. O‘zingizdagi ishlayotgan
tizimni avval zaxiralash mumkin. Yangi Live versiyasida menyu nomlari biroz farq qilishi mumkin.

Manbalar:
- [Clonezilla stable](https://clonezilla.org/downloads/download.php?branch=stable)
- [Stable release notes](https://clonezilla.org/downloads/stable/release-notes.php)
- [Alternative branch](https://www.clonezilla.org/downloads/download.php?branch=alternative)
- [Kali 2026.3](https://www.kali.org/blog/kali-linux-2026-3-release/)
