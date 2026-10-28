# O‘rnatish

## Kerakli muhit

Linux, Python **3.10 yoki yangiroq**, `lsblk` va `findmnt` (util-linux), GNU `dd`
(coreutils). Kali’da odatda mavjud. Python paketlari yoki pip talablari yo‘q.
Windows/macOS ichidan yordamchi bilan xom disk yozish qo‘llanmaydi.

Tekshiring:

```bash
python3 --version
lsblk --version
dd --version
```

Agar zarur paketlar bo‘lmasa, Kali/Debian’da:

```bash
sudo apt update
sudo apt install python3 util-linux coreutils
```

Klonlash uchun butun tizimni yangilash shart emas. Repo Clonezilla yoki Kali ISO
faylini o‘z ichiga olmaydi; rasmiy yuklash manbalari [SOURCES.md](SOURCES.md) da.

## ZIP orqali

GitHub’da shu repo sahifasi → Code → Download ZIP → Extract.
Fayl menejerida ochilgan papkada **Open in Terminal** ni bosing.

```bash
python3 kali_clone.py --version
python3 kali_clone.py doctor
python3 install.py
"$HOME/.local/bin/kali-clone" --version
```

`install.py` ni sudo bilan ishlatmang. Dastur odatda
`~/.local/share/kali-portable-clone/kali_clone.py` ga ko‘chadi, ishga tushiruvchi
esa `~/.local/bin/kali-clone` da yaratiladi. `XDG_DATA_HOME` belgilangan bo‘lsa,
ma’lumot papkasi unga moslashadi. Repo keyinchalik ko‘chirilsa ham o‘rnatilgan
buyruq ishlaydi. O‘rnatish tizim PATH sozlamalarini o‘zgartirmaydi.

`kali-clone: command not found` bo‘lsa to‘liq yo‘l bilan ishlating:

```bash
"$HOME/.local/bin/kali-clone" doctor
```

## Yangilash / olib tashlash

Yangi repo nusxasidan `python3 install.py` ni qayta bajaring.

```bash
python3 uninstall.py
```

Olib tashlash faqat yordamchining o‘z fayllarini o‘chiradi; disklar va boshqa
foydalanuvchi fayllariga tegmaydi.
