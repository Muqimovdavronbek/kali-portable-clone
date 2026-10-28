# Clonezilla fleshkasini tayyorlash

1. [Rasmiy stable sahifadan](https://clonezilla.org/downloads/download.php?branch=stable)
   **amd64 ISO** oling. Muayyan ISO faylining rasmiy SHA256 qiymatini ham oling.
   Internetdagi tasodifiy izohdan hash olmang. Faylning o‘zidan hisoblangan hash
   bilan uning o‘zini tekshirish ishonchli manba tekshiruvi bo‘la olmaydi.
2. Fleshka ustidagi kerakli fayllarni boshqa joyga saqlang.
3. Disks ilovasida fleshkaning ulangan bo‘limlarini **■** orqali ajrating.
   Swap sifatida foydalanilayotgan bo‘lim ham faol bo‘lmasin. Yordamchi ularni
   o‘zi majburlab ajratmaydi.

Quyidagi uch qiymatni o‘zingizniki bilan almashtiring:

```bash
ISO="$HOME/Downloads/clonezilla-live-3.3.3-37-amd64.iso"
FLESHKA="/dev/disk/by-id/usb-HAQIQIY_FLESHKA_ID"
SHA256="RASMIY_64_BELGILI_SHA256_QIYMATI"
```

Avval yozmasdan tekshiring:

```bash
python3 kali_clone.py flash --iso "$ISO" --device "$FLESHKA" --sha256 "$SHA256"
```

Rasmiy hash mos, qurilma butun USB disk, sig‘imi yetarli va barcha bo‘limlari
ajratilgan bo‘lsa, buyruq `DRY RUN` rejasini chiqaradi. Hali hech narsa yozilmaydi.

**Fleshkaning modeli va serialini tekshirgandan keyin**:

```bash
sudo python3 kali_clone.py flash --iso "$ISO" --device "$FLESHKA" --sha256 "$SHA256" --write
```

Dastur ekranda `ERASE ...` jumlasini ko‘rsatadi. O‘sha jumlani aynan kiriting.
`yes`, quvur orqali javob yoki `--yes` bilan tasdiqlash yo‘q.
Disk qayta tekshiriladi; almashgan yoki qayta avtomatik ulangan bo‘lsa yozish bekor qilinadi.

**Yozish fleshkadagi mavjud ma’lumotlarni o‘chiradi.** ISO yozish va kompyuter
diskini klonlash boshqa-boshqa amallar. Bu buyruq Kali ichki diskini nusxalamaydi.

O‘rnatilgan buyruq bilan ishlashni xohlasangiz `python3 kali_clone.py` o‘rniga
`"$HOME/.local/bin/kali-clone"` yozing. Sudo ishlatilganda ham shu to‘liq yo‘lni bering.

Yozish xatosiz tugagach kompyuterni to‘liq o‘chiring, Boot Menu orqali fleshkani
tanlang. Fleshka ishlamasa ISO xeshi, USB port, USB boot sozlamasi va yuklash rejimini tekshiring.
