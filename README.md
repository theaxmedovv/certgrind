# 🎯 Bilimdon

Maktab o'quvchilari uchun real vaqtda ishlaydigan, ko'chirishga qarshi himoyali onlayn test-o'yin platformasi (Kahoot uslubida).

**Texnologiyalar:** Python 3.12, Django 5, Django Channels + Daphne, Redis, PostgreSQL, Celery, Alpine.js, Tailwind CSS (CDN), Chart.js, openpyxl, qrcode.

## Loyiha tuzilishi

Hammasi **bitta Django loyihasi** (`config`) ichida, bitta baza va bitta login tizimi bilan ishlaydi:

| Ilova | Vazifasi |
|---|---|
| `accounts` | O'qituvchi kirishi, sozlamalar, umumiy shablon teglari (`{% active %}`) va context processor |
| `questions` | Fanlar, mavzular, savollar, sinflar, Excel import, test to'plamlari |
| `rooms`, `quiz`, `stats` | Jonli test xonalari, o'yin jarayoni (WebSocket), natijalar va statistika |
| `students` | O'quvchi hisobi, bosh sahifa, mashq testlari, profil; o'qituvchi uchun o'quvchilar ro'yxati |
| `pcep` | PCEP (Python) sertifikatiga tayyorgarlik: modul testlari, aralash test, imtihon rejimi, savollar banki |
| `lessons` | Python darslari: 22 ta dars, kodni brauzerda ishga tushirish, mini testlar, mashqlar va o'quvchi jarayoni |
| `journal` | Baholash jadvali: har bir sinf uchun kunlik rangli baholar va umumiy natija |

Manzillar:
- **O'quvchi:** `/` (bosh sahifa), `/darslar/`, `/mashq/`, `/statistikam/`, `/profil/`, `/pcep/` — PCEP va darslar ham o'quvchi kabinetining bo'limlari (umumiy menyu bilan).
- **O'qituvchi:** `/panel/...` — xonalar, savollar, o'quvchilar, **Python darslari** (`/panel/darslar/` — o'quvchilar jarayoni) va **PCEP bo'limi**: `/panel/pcep/` (natijalar), `/panel/pcep/savollar/` (savollar, Excel import/eksport, yordam).
- Eski `/pcep/manage/...` manzillari avtomatik ravishda `/panel/pcep/savollar/...` ga yo'naltiriladi.

Shablonlar: o'quvchi sahifalari `templates/student/base.html`, o'qituvchi sahifalari `templates/teacher/base.html` ramkasidan foydalanadi. PCEP sahifalari ham shu ramkalarga ulangan: o'qituvchi testni sinab ko'rsa, o'qituvchi paneli ichida ochiladi.

## PCEP savollari
- Panelda: *PCEP savollari → Yangi savol* (bitta-bitta) yoki *Excel import* (ko'plab). Ikkalasi ham avval savollar **qayerga** qo'shilishini so'raydi (modul, Practice yoki Final test). Shablon va qoidalar — *Yordam* sahifasida va `docs/pcep/SAVOL_QOSHISH.md` da.
- *PCEP savollari → Modullar* (`/panel/pcep/modullar/`): rasmiy 1–4 modul va o'qituvchi qo'shadigan **qo'shimcha modullar** (5, 6, …). Qo'shimcha modulning o'quvchilar uchun o'z testi bor, aralash test va imtihonga kirmaydi.
- Buyruqlar:
```bash
python manage.py import_pcep_excel savollar.xlsx --dry-run   # avval faqat tekshirish
python manage.py import_pcep_excel savollar.xlsx             # Excel'dan yuklash (--update: mavjudlarini yangilash; --target 5: hammasini 5-modulga)
python manage.py export_pcep_excel pcep_savollar.xlsx        # .xlsx ga eksport (tushuntirishlari bilan)
python manage.py import_pcep                                 # JSON fayllardan boshlang'ich yuklash
```
- `docs/pcep/qoshimcha_savollar_18.xlsx` — har bir modulni 35 ta savolga yetkazadigan 18 ta qo'shimcha savol (1-modulga 7, 2-ga 2, 3-ga 7, 4-ga 2). Serverda bir marta yuklang: *PCEP savollari → Excel import* yoki `python manage.py import_pcep_excel docs/pcep/qoshimcha_savollar_18.xlsx`. Qayta yuklansa, takrorlar o'tkazib yuboriladi. Javoblari `pcep/test_extra_questions.py` da haqiqiy Python bilan tekshiriladi.

## Python darslari
- 22 ta dars: `print()` dan `*args, **kwargs` gacha. Mavzular tartibi [python.sariq.dev](https://python.sariq.dev/) «Dasturlash asoslari» kursiga mos; matnlar, misollar, testlar va mashqlar shu loyiha uchun yangidan yozilgan (qo'shimcha o'qish uchun sariq.dev va [w3schools.com/python](https://www.w3schools.com/python/) havolalari berilgan).
- Har bir dars — `lessons/content/NN-slug.md` fayli (Markdown). Maxsus bloklar: ` ```python ` (ishga tushiriladigan kod), ` ```py ` (faqat ko'rsatish), ` ```output ` (natija), ` ```stdin ` (`input()` qiymatlari), ` ```quiz ` (mini test), ` ```solution ` (mashq yechimi). Format to'liq — `lessons/content.py` boshida.
- Kod o'quvchining brauzerida ishlaydi ([Pyodide](https://pyodide.org/), `cdn.jsdelivr.net` dan yuklanadi — internet kerak), serverda hech qanday kod bajarilmaydi. 10 soniyadan uzun ishlagan kod (cheksiz tsikl) avtomatik to'xtatiladi.
- Darsni tahrirlagandan keyin `pytest lessons` ni ishga tushiring: barcha misollar haqiqiy Python'da bajarilib, ` ```output ` bloklari va test javoblari bilan solishtiriladi.

## Baholash jadvali
- *O'qituvchi paneli → Baholash jadvali* (`/panel/baholash/`): sinfni tanlang, jadval bugungi sana bilan ochiladi; «Boshqa sana» orqali oldingi kunlar ko'riladi va tuzatiladi.
- Ustunlar: Hulq baholash, Qatnashish, Vazifa, Husni hat, Umumiy natija, Izoh. Tanlov darhol saqlanadi.
- Yashil=2, Sariq=1, Qizil=0 ball. To'rtta bahoning o'rtachasi 1,5 va undan yuqori — Yashil, 0,6 dan past — Qizil, qolgani — Sariq (to'rttalasi qo'yilmaguncha natija chiqmaydi).
- Jadvalda sinfning faol (tasdiqlangan) o'quvchilari ko'rinadi.

## Mac'da o'rnatish

### 1. Dasturlar
```bash
# Python 3.12 va Redis (Homebrew)
brew install python@3.12 redis
brew services start redis        # yoki: redis-server
```
**PostgreSQL** — [Postgres.app](https://postgresapp.com) orqali o'rnatilgan va ishlab turgan bo'lishi kerak (port 5432). Baza `test_oyindb` yaratilgan bo'lishi kerak:
```bash
psql -U postgres -c "CREATE DATABASE test_oyindb;"   # agar hali yaratilmagan bo'lsa
```

### 2. Loyiha
```bash
cd test-o\'yin                       # loyiha papkasi
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

cp .env.example .env                 # so'ng .env ichiga DB_PASSWORD ni yozing
python manage.py migrate
python manage.py createsuperuser     # o'qituvchi hisobi (yoki: python manage.py seed_demo)
```
`python manage.py seed_demo` — sinash uchun `ustoz / ustoz12345` o'qituvchisi, sinflar va 6 ta savol yaratadi.

> O'qituvchilarni `/admin/` orqali qo'shasiz (Foydalanuvchilar bo'limi).

## Ishga tushirish

Har birini alohida terminalda:

```bash
# 1) Veb-server (HTTP + WebSocket). Dasturlash uchun (statik fayllarni ham beradi):
python manage.py runserver 0.0.0.0:8000
#    yoki toza Daphne:
#    daphne -b 0.0.0.0 -p 8000 config.asgi:application   (statik fayllar uchun nginx/whitenoise kerak)

# 2) Celery worker (taymer tugaganda avtomatik topshirish, muzlatish tugashi)
celery -A config worker -l info
```

Brauzerda:
- O'qituvchi: <http://localhost:8000/accounts/login/> → `/panel/`
- O'quvchi: <http://localhost:8000/> yoki QR-kod orqali

Telefonlar ulanishi uchun kompyuter va telefon bitta Wi-Fi'da bo'lsin; QR-kod `http://<kompyuter-IP>:8000/kirish/<kod>/` manzilini beradi — o'qituvchi sahifasini ham shu IP orqali oching (`http://192.168.x.x:8000/panel/`), aks holda QR `localhost`ni ko'rsatadi. `.env` da `ALLOWED_HOSTS` ga shu IP yoki `*` kiriting.

### Redis'siz sinab ko'rish (faqat dasturlash)
`.env` ga `DEV_NO_REDIS=True` yozing: kanal qatlami xotirada ishlaydi, Celery vazifalari o'tkazib yuboriladi (taymer tugashi serverda "dangasa" tekshiriladi). Faqat **bitta** jarayon bilan ishlaydi.

## O'quvchi hisobi
- **Sinf kodi** (6 belgi) har sinf uchun avtomatik yaratiladi: *Sinflar* sahifasida ko'rinadi, o'qituvchi uni yangilashi va «tasdiqlash»ni yoqishi mumkin.
- **Ro'yxatdan o'tish** `/royxat/`: sinf kodi → ism va familiya → shaxsiy login kodi (6–20 lotin harf/raqam, unikal, oddiy kodlar rad etiladi, ikki marta kiritiladi). Kod ochiq saqlanmaydi (HMAC xesh).
- **Bosh sahifa:** 📚 Python darslari (davom ettirish va jarayon), 🎮 Guruh o'yini (faqat o'qituvchi xonasiga qo'shilish), 📝 Mashq testi, 🐍 PCEP, 📊 Statistikam. **Profil** `/profil/`: kartalar, o'sish grafigi, urinishlar tarixi, kuchli/zaif mavzular, nishonlar.
- **Mashq testi** `/mashq/`: mavzular, 10–100 savol, o'rganish rejimi, ixtiyoriy taymer, «Zaif mavzularim bo'yicha mashq». O'qituvchi sinf uchun yoqadi/o'chiradi va mavzularni ochib-yopadi (*Sinflar → Mashq sozlamalari*).
- **O'qituvchi:** *O'quvchilar* (jadval, tasdiq kutayotganlar, o'quvchi tafsiloti, «takror ism») va *Sinf tahlili*.

## Ishlash tartibi
1. **Sinflar** bo'limida sinflarni qo'shing; **Savollar** bo'limida savollar yarating yoki Excel'dan import qiling (shablonni yuklab oling).
2. **Yangi xona**: savollarni tanlang, vaqt, parol va sozlamalarni kiriting. Xona 6 xonali raqam oladi, savollarning **nusxasi** saqlanadi.
3. **📺 Proyektor** tugmasi — QR-kod va xona raqamini katta ekranda ko'rsatadi.
4. O'quvchilar **hisobiga kirib** (sinf kodi bilan o'zlari ro'yxatdan o'tgan, shaxsiy login kodi bilan kiradi) xona raqami va paroli bilan qo'shiladi → kutish xonasi. Ism va sinf profildan olinadi.
5. **START** → o'quvchilarda "Testni boshlash" tugmasi chiqadi, bosganda to'liq ekranga o'tadi.
6. Pauza, +vaqt, qoidabuzarliklar, kech kirish so'rovlari, jonli reyting — hammasi xona boshqaruv sahifasida.
7. Yakunda podium, **Natijalarni ko'rishga ruxsat berish**, Excel eksport va statistika.

## Himoya va adolat qoidalari
- To'g'ri javoblar o'quvchi brauzeriga test tugamaguncha **yuborilmaydi**; ball, vaqt, super-kuchlar serverda hisoblanadi.
- Savollar va variantlar tartibi har bir o'quvchi uchun bir marta aralashtirilib bazada saqlanadi.
- Bir o'quvchi — bitta brauzer: session token `localStorage` + `HttpOnly` cookie'da; WebSocket ikkalasi mos kelgandagina ochiladi. Xuddi shu o'quvchining ikkinchi oynasi ochilsa, eskisi yopiladi.
- Fullscreen'dan chiqish, oyna/tab almashtirish, PrintScreen, DevTools — darhol chetlatish; internet uzilishi qoidabuzarlik emas. Javoblar `client_uuid` bilan idempotent.

## Testlar
```bash
pytest
```
Test sozlamalari (`config/test_settings.py`) Redis talab qilmaydi; PostgreSQL kerak (`test_` prefiksli vaqtinchalik baza yaratiladi).

## Cheklovlar
- **iPhone (iPhone Safari)** Fullscreen API'ni qo'llamaydi, shuning uchun test iPhone'da boshlanmaydi. Kompyuter, planshet yoki Android ishlating.
- Tailwind, Alpine, Chart.js va konfetti CDN orqali yuklanadi — maktabda internet bo'lishi kerak. Oflayn kerak bo'lsa, fayllarni `static/vendor/` ga yuklab, `templates/base.html` dagi havolalarni almashtiring.
- Brauzer tomonidagi himoya (Ctrl+C, F12, ...) to'liq kafolat bermaydi; asosiy himoya — serverdagi nazorat va qoidabuzarlik jurnali.
- Rasm bo'lsa, xona yaratilganda fayl `media/snapshots/` ga nusxalanadi.

## Dizayn tizimi
- **Tokenlar:** barcha ranglar `static/css/app.css` dagi `:root` CSS o'zgaruvchilarida (RGB kanallari), `templates/base.html` dagi Tailwind config'ga ulangan (`bg-brand`, `text-sun`, `bg-ok/20` ...). Tungi rejim `.dark` klassi bilan o'qituvchi panelida.
- **Shriftlar:** o'quvchi ekranlari — Baloo 2 / Nunito, o'qituvchi paneli — Inter (Google Fonts). Raqamlar `tabular-nums`.
- **Javob tugmalari:** ▲ qizil, ◆ ko'k, ● sariq, ■ yashil, ★ binafsha, ⬢ to'q sariq (rang + shakl).
- **Avatar yo'q:** hamma joyda standart odam ikonkasi, foni o'quvchi ID si asosida palitradan avtomatik beriladi (`students/palette.py`).
- **Kutubxonalar:** GSAP (count-up, uchish), canvas-confetti, Lucide ikonkalari, Chart.js, lottie-web (ixtiyoriy).
- **Ovozlar:** Web Audio API orqali sintez qilingan (`static/js/sound.js`), umumiy balandlik va o'chirish bilan. Howler.js ishlatilmaydi — ovoz fayllari yo'q.
- **Lottie:** `static/lottie/freeze.json`, `steal.json`, `win.json` fayllarini qo'ysangiz o'ynaydi (hozir CSS/GSAP animatsiyalari ishlaydi).
- `prefers-reduced-motion` yoqilgan bo'lsa animatsiyalar o'chiriladi/soddalashadi.
- Klaviatura: savol ekranida `1`–`6` tugmalari bilan javob berish mumkin.

## Excel import (fan, mavzu, savol, to'plam)
Bitta `.xlsx` fayl, 3 varaq: **Savollar**, **To'plamlar**, **To'plam savollari** (bo'sh shablon: panelda "Excel import" → "Shablonni yuklab olish").

```bash
python manage.py import_questions python_test_savollari.xlsx --subject "Python"
# ixtiyoriy: --teacher <username> --grade "8-sinf"
```
Takroriy importda mavjud mavzu, savol va to'plamlar qayta yaratilmaydi; xatoli qatorlar (qator raqami va sababi bilan) ko'rsatiladi, to'g'rilari saqlanadi.

## Savollar soni va taqsimot (to'plam generatori)
- Hajm **10–100** (slayder qadami 5, raqam maydoni, 10…100 tugmalari). Tanlangan mavzularda savol kam bo'lsa, testga bazadagi eng ko'pi tushadi va sahifa nechta mavzu kerakligini maslahat qiladi.
- Taqsimot usullari: teng (qoldiq tasodifiy mavzularga), proporsional, oxirgi mavzuga urg'u (40%), to'liq tasodifiy. Jami doim tanlangan songa aynan teng; mavzuda savol yetmasa ortgan qism boshqalarga o'tadi; hech bir mavzu 0 olmaydi (son mavzulardan kam bo'lgan holat bundan mustasno).
- Qo'lda [−]/[+] — farq qulflanmagan mavzulardan olinadi/qo'shiladi, o'zgargan mavzu 🔒 bo'ladi; «Avtomatikka qaytarish» qulflarni olib tashlaydi. Qo'lda sozlangan taqsimot to'plamda saqlanadi va «Qayta aralashtirish» da ham o'zgarmaydi.
- «Barcha to'plamlarni yaratish» zinapoyasiga «barcha mavzular → 100 ta» qo'shilgan. Xona yaratishda vaqt tavsiyasi: har savolga ~30 soniya.
