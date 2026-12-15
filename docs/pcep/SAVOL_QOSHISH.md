# PCEP'ga savol qo'shish: qisqa yo'riqnoma

Hamma narsa o'qituvchi hisobi bilan kirilgan holda `/panel/pcep/savollar/` sahifasida. O'quvchilar bu sahifalarga kira olmaydi.
Batafsil qoidalar: shu sahifadagi **Yordam** havolasi yoki shablondagi **Ko'rsatma** varag'i (ikkalasi bir xil matn).

## Qaysi yo'lni tanlash

| Holat | Yo'l |
|---|---|
| 1–3 ta savol, yoki interaktiv savolni ko'rib sinab ko'rmoqchisiz | **Forma**: `/panel/pcep/savollar/yangi/` |
| Ko'p savol (o'nlab, yuzlab) | **Excel**: `/panel/pcep/savollar/import/` |
| Mavjud savolni to'g'rilash | Ro'yxatda **Tahrirlash** (yoki Excel'ga yuklab olib, tuzatib, «Mavjudlarini ham yangila» bilan qaytarish) |
| Yangi mavzu uchun alohida test kerak | **Modullar**: `/panel/pcep/modullar/` → «Yangi modul qo'shish» (pastga qarang) |

## A. Bitta-bitta (forma)

1. `/panel/pcep/savollar/yangi/` → avval **savol qayerga qo'shilishini** tanlang (1–4-modul, qo'shimcha modul, Practice yoki Final test; shu yerning o'zida «Yangi modul» ham qo'shsa bo'ladi), keyin savol turini (6 ta karta; har birida o'quvchi nimani ko'rishi yozilgan).
2. Chapda to'ldiring (Bo'lim, Savol matni, javoblar), o'ngda o'quvchi ko'radigan ko'rinish yangilanib turadi.
3. **Sinab ko'rish** — savolni o'zingiz yeching: haqiqiy baholash ishlatiladi, to'g'ri javob va tushuntirish ko'rsatiladi.
4. **Saqlash** yoki **Saqlab, yana qo'shish** (bank/modul/bo'lim saqlanadi).
5. Xato bo'lsa, u tegishli maydon ostida yoziladi. Bunday savol bazada bo'lsa — mavjud savolga havola chiqadi.

Nusxa: ro'yxatda **Nusxa** — savol shu savol asosida ochiladi (№ bo'sh). O'chirish: faqat o'quvchilar hali yechmagan savolni; yechilgan savol o'chirilmaydi (natijalar buzilmasligi uchun), uni tahrirlang.

## B. Ko'plab (Excel)

1. `/panel/pcep/savollar/shablon/` dan shablonni yuklab oling (yoki: `python manage.py export_pcep_excel shablon.xlsx --template`).
2. **Ko'rsatma** varag'ini o'qing. **Savollar** varag'ida 7 ta NAMUNA qatori bor (Belgi = NAMUNA; yuklanmaydi).
3. Savollaringizni namunalar ostiga yozing. Majburiy ustunlar: **Bo'lim, Tur, Savol matni** (+ turga xos ustunlar).
4. `/panel/pcep/savollar/import/` → **savollar qayerga qo'shilsin?** (Fayldagidek — har qatordagi Bank va Modul bo'yicha; yoki bitta modul / test — unda fayldagi Bank va Modul e'tiborga olinmaydi; kerak bo'lsa «Yangi modul qo'shish») → faylni tanlang → **Tekshirish**. Jadvalda har qator: ✓ tayyor / ⚠ ogohlantirish / ✗ xato (Excel'dagi qator raqami va ustun nomi bilan). Qatorni bossangiz savol ko'rinadi. Baza hali o'zgarmaydi.
5. **Tasdiqlab yuklash**. Xatoli qator bo'lsa, standart holda HECH NARSA yuklanmaydi; «faqat to'g'rilarini yuklash» belgisi bilan tayyorlari yuklanadi.
6. Xatoli qatorlarni «Excel'da yuklab olish» orqali oling, tuzating va qayta yuklang.

Buyruq satri (server): 

```
python manage.py import_pcep_excel fayl.xlsx --dry-run      # faqat tekshiradi
python manage.py import_pcep_excel fayl.xlsx                # yuklaydi
python manage.py import_pcep_excel fayl.xlsx --update       # mavjudlarini ham yangilaydi
python manage.py import_pcep_excel fayl.xlsx --only-valid   # xatolilarini o'tkazib yuboradi
python manage.py import_pcep_excel fayl.xlsx --target 3     # hammasini 3-modulga (qo'shimcha modul raqami, practice yoki final ham bo'ladi)
python manage.py export_pcep_excel chiqish.xlsx [--bank module --module 2 --type code_gap]
```

## 6 tur qanday yoziladi (Excel va forma bir xil ustunlarni ishlatadi)

| Tur | Ustunlar | Misol |
|---|---|---|
| `single` | Variant A…F, To'g'ri javob | `B` |
| `multiple` | Variant A…F, To'g'ri javob(lar) | `A, C` |
| `match` | Bloklar, Katakchalar, Javob | Javob: har katakcha uchun bitta qator, blok raqami: `2⏎3⏎1⏎4` |
| `order` | Bloklar (TO'G'RI tartibda) | har element yangi qatorda |
| `categorize` | Bloklar, Katakchalar/Toifalar, Javob, Oldindan joylangan | Javob: toifa raqami; Oldindan: `6=1` |
| `code_gap` | Bloklar, Kod shabloni, Javob, (To'g'ri kod, Kutiladigan natija) | Shablon: `{{1}}{{2}}{{3}}` |

Excel katagida yangi qator: **Alt+Enter**. Blok matni `=` bilan boshlansa, oldiga `'` qo'ying (`'=`).

## Modullar

- `/panel/pcep/modullar/`: imtihonning 4 ta rasmiy moduli va siz qo'shgan **qo'shimcha modullar** (5, 6, …). Qo'shimcha modulga faqat nom beriladi, raqami o'zi qo'yiladi.
- Qo'shimcha modulning o'quvchilar uchun o'z testi bor (PCEP sahifasida, birinchi savol qo'shilgach ko'rinadi). Aralash test va imtihon rejimi faqat rasmiy 1–4 modullardan tuziladi.
- Qo'shimcha modul savollarida **Bo'lim ixtiyoriy**; berilsa, istalgan PCEP bo'limi (1.1 … 4.3) bo'lishi mumkin va statistika shu bo'lim bo'yicha ham yig'iladi.
- Qo'shimcha modulga 1–4-modullardagi savolni ham qo'shsa bo'ladi (masalan takrorlash moduli uchun): takror faqat shu modulning o'zida tekshiriladi.
- Qo'shimcha modul nomini o'zgartirish mumkin. O'chirish — faqat bo'sh bo'lsa (savollari va o'quvchi urinishlari yo'q). Rasmiy modullar o'zgarmaydi.

## Muhim qoidalar

- **№ (tartib raqami)** bo'sh qolsa, keyingi bo'sh raqam beriladi. Band raqam (boshqa matnli savol) — xato, jimgina o'tkazilmaydi.
- **Takror savol** (bank + matn + kod bir xil; qo'shimcha modulda — shu modulning o'zida) yuklanmaydi; «takror» deb hisoblanadi.
- **Tekshirilgan (verified)**: o'zi belgilanmaydi, faqat siz «ha» yozsangiz, yoki `code_gap`da «Kutiladigan natija» to'g'ri chiqsa.
- **Baholash**: o'quvchi uchun savol faqat HAMMA javob to'g'ri bo'lsagina to'g'ri hisoblanadi, qisman ball yo'q.
- Cheklov: bir faylda ko'pi bilan 1000 qator, 5 MB; bir yuklashda ko'pi bilan 50 ta `code_gap` kodi sinab ko'riladi.
