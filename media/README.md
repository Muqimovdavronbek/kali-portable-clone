# Video va kadrlar

`Kali_real_monitor_video.mp4`: o‘zbekcha ovozli, 1920×1080, taxminan **7:43**.
Namoyish virtual kompyuterda yozilgan. Undagi Kali/Clonezilla oynalari haqiqiy,
disklar esa o‘quv uchun yaratilgan demo qurilmalardir.

| Vaqt | Qism |
| --- | --- |
| 00:00 | Demo va disk nomlari haqida eslatma |
| 00:20 | lsblk: ichki disk, tashqi disk va fleshka |
| 00:44 | Root bo‘lim va oldingi sinov fayli |
| 01:06 | ISO fayli va demo fleshkaga yozish |
| 01:39 | Clonezilla’ni yuklash |
| 02:05 | Til, klaviatura va ish rejimi |
| 02:56 | Source — manba disk |
| 03:19 | Target — nishon disk |
| 03:43 | Bo‘lim jadvali va tasdiqlar |
| 04:43 | Nusxalash jarayoni |
| 05:12 | Legacy demo uchun UEFI qo‘shish izohi |
| 06:02 | GRUB removable yuklagichi |
| 06:30 | Faqat tashqi disk bilan boshqa VM |
| 06:56 | Nusxadan ochilgan Kali va sinov fayli |
| 07:20 | UUID va haqiqiy disk tuzilmasi haqida eslatma |

SRT va VTT subtitrlar shu yozuvdan chiqarilgan. Rasmlar videoning o‘zidan olingan.
`disk-map.svg` — qo‘llanma uchun tuzilgan aniq vazifa sxemasi, terminal skrinshoti emas.
GitHub MP4’ni ijro etmasa, fayl sahifasida **Download raw file** orqali yuklab,
VLC yoki telefon pleyerida oching. Yonidagi SRT faylni ham bir xil papkaga qo‘ysangiz,
ko‘p pleyerlar uni topadi. Videoda subtitr trek ham bor.

## E’tiborli farqlar

- ISO yozilganidan keyingi namoyishda moslik sabab Clonezilla virtual DVD’dan ochilgan.
  Bu fleshkadan yuklanishning har bir haqiqiy apparatda sinovi emas.
- Tashqi disk Kali’da `/dev/sda`, Clonezilla VM’da `/dev/vdb` bo‘lib ko‘rinadi:
  model/serial/hajm orqali solishtirilgan.
- Legacy → UEFI uchun yangi EFI yaratish faqat demo diskning bo‘sh joyiga moslangan.
  Shu raqamlarni haqiqiy diskka ko‘chirmang; [UEFI qo‘llanmasini](../docs/05_UEFI.md) o‘qing.
- Yordamchi dastur videodan keyin yaratilgan va undagi xom `dd` buyrug‘iga qo‘shimcha
  tekshiruvlar beradi. Haqiqiy yozishda [flash yo‘riqnomasidan](../docs/03_FLASH.md) foydalaning.

Fayl hajmlari, davomiylik va SHA256 qiymatlari `manifest.json` da qayd etilgan.
