---
title: Yozish qoidalari, tezlik va SEO
part: sifat
summary: HTML kodini toza yozish qoidalari — doctype, kichik harf, yopilgan teglar, qo'shtirnoq, alt, o'lcham, chekinish, fayl nomlari; sahifani tez yuklash; qidiruv tizimlari uchun SEO — title, description, sarlavhalar, Open Graph
minutes: 30
w3s: html5_syntax html_performance html_seo_meta
---

Brauzer xato yozilgan HTML'ni ham ko'pincha ko'rsatadi. Lekin toza yozilgan kodni o'qish, o'zgartirish va xatosini topish oson; tez yuklanadigan sahifa foydalanuvchiga qulay; to'g'ri belgilangan sahifani qidiruv tizimlari yaxshi topadi.

## Qoidalar

1. Har bir sahifa `<!DOCTYPE html>` bilan boshlanadi, `<html lang="..">`, `<head>`, `<body>` teglari bo'ladi.
2. Teg va atribut nomlari kichik harflarda, atribut qiymatlari qo'shtirnoqda, hamma teglar yopilgan.
3. Har bir `<img>` da `alt`, `width` va `height` bo'lsin.
4. Ichma-ich elementlar 2 probel bilan chekinib yoziladi; bo'sh qatorlar faqat katta bloklar orasida.
5. Fayl nomlari kichik harflarda, probelsiz: `dars-jadvali.html`, `logo.png`. Ba'zi serverlar katta-kichik harfni farqlaydi.
6. Sahifa tez yuklanishi uchun: rasmlar kichik hajmda, keraksiz fayllar yo'q, skriptlar sahifa oxirida yoki `defer` bilan.
7. Qidiruv tizimlari uchun: aniq `<title>`, `<meta name="description">`, bitta `<h1>` va tartibli sarlavhalar.

## Toza kod qoidalari

### Kichik harf va yopilgan teglar

```htm
<!-- Yomon -->
<BODY>
<P>Bu paragraf
<P>Bu paragraf

<!-- Yaxshi -->
<body>
  <p>Bu paragraf</p>
  <p>Bu paragraf</p>
</body>
```

### Atributlar

```htm
<!-- Yomon: qo'shtirnoqsiz, probel bilan -->
<table class=jadval katta>
<a href = "#">

<!-- Yaxshi -->
<table class="jadval katta">
<a href="#">
```

`=` belgisining ikki tomonida probel qo'ymang.

### Rasm

`alt` — rasm ko'rinmasa yoki ekran o'qish dasturi uchun. `width` va `height` — brauzer rasm yuklanmasdan oldin uning joyini ajratadi, sahifa sakramaydi:

```html
<img src="/static/img/frontend/olma.svg" alt="Qizil olma" width="100" height="100">
<img src="/static/img/frontend/bunday-fayl-yoq.png" alt="Bu rasm yo'q, lekin joyi ajratilgan" width="200" height="60">
<p>Ikkinchi rasm yuklanmadi, lekin uning joyi va alt matni ko'rinib turibdi.</p>
```

### Chekinish va izohlar

Ichma-ich elementlar chekinib yoziladi — shunda tuzilma ko'rinib turadi:

```html
<ul>
  <li>Mevalar
    <ul>
      <li>Olma</li>
      <li>Nok</li>
    </ul>
  </li>
</ul>
<!-- Qisqa izoh bir qatorda -->
<!--
  Uzun izoh bir necha qatorda
  yoziladi va chekinib turadi.
-->
<p>Izohlar ko'rinmaydi.</p>
```

### head qismi

Har bir sahifada kamida shu qatorlar bo'lsin:

```htm
<!DOCTYPE html>
<html lang="uz">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Sahifa nomi — Sayt nomi</title>
  <link rel="stylesheet" href="css/style.css">
</head>
```

* `<link rel="stylesheet">` da `type="text/css"` yozish shart emas;
* `<script>` da `type="text/javascript"` yozish shart emas.

### Fayl nomlari

| Yomon | Yaxshi | Nima uchun |
|---|---|---|
| `Dars Jadvali.HTML` | `dars-jadvali.html` | Probel va katta harf yo'q |
| `rasm1.JPG` | `rasm1.jpg` | Kengaytma kichik harfda |
| `Bosh_sahifa.html` | `index.html` | Bosh sahifa doim `index.html` |

Server manzilda fayl nomi berilmasa (`https://example.uz/`), `index.html` ni ochadi.

## Sahifani tez yuklash

Sahifa qanchalik tez ochilsa, foydalanuvchi shunchalik kam kutadi. Qidiruv tizimlari ham tez sahifalarni yuqoriroq ko'rsatadi.

| Nima qilish kerak | Qanday |
|---|---|
| Rasmlarni kichraytirish | Kerakli o'lchamda saqlash, `.webp` yoki siqilgan `.jpg` |
| Pastdagi rasmlarni keyin yuklash | `loading="lazy"` atributi |
| Rasm joyini ajratish | `width` va `height` |
| Skript sahifani to'xtatmasligi | `<script>` ni `</body>` oldiga qo'yish yoki `defer` |
| Fayllar soni kam bo'lishi | Bitta CSS va bitta JS fayl, keraksiz kutubxonalarsiz |
| Kod hajmi kichik bo'lishi | Ishlatilmaydigan CSS va HTML'ni o'chirish |

```htm
<!-- Sahifa pastidagi rasm: ekranga yaqinlashganda yuklanadi -->
<img src="rasmlar/galereya-12.jpg" alt="Galereya" width="400" height="300" loading="lazy">

<!-- Skript HTML o'qib bo'lingandan keyin ishga tushadi -->
<script src="js/app.js" defer></script>
```

`loading="lazy"` ni sahifa tepasidagi (birinchi ko'rinadigan) rasmlarga qo'ymang — ular darhol kerak.

## SEO: qidiruv tizimlari uchun

SEO (Search Engine Optimization) — sahifani Google, Yandex kabi qidiruv tizimlari to'g'ri tushunishi va topishi uchun tayyorlash.

| Element | Nima uchun |
|---|---|
| `<title>` | Qidiruv natijasidagi ko'k sarlavha; 50–60 belgi |
| `<meta name="description">` | Sarlavha ostidagi tavsif; 150–160 belgi |
| `<h1>` — `<h6>` | Sahifa tuzilishi; bitta `<h1>` |
| `alt` | Rasm qidiruvi rasm mazmunini shundan biladi |
| Semantik teglar | Asosiy mazmun qayerda ekanini ko'rsatadi |
| `<html lang>` | Sahifa tili |

```htm
<head>
  <meta charset="UTF-8">
  <title>Palov retsepti — oson va mazali | Oshxona</title>
  <meta name="description" content="Uyda palov tayyorlash: masalliqlar ro'yxati va 5 bosqichli retsept rasmlar bilan.">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="https://oshxona.example.uz/palov">
</head>
```

* `robots` — qidiruv tizimiga sahifani ro'yxatga olish (`index`) va havolalariga o'tish (`follow`) mumkinligini aytadi; `noindex` — ro'yxatga olmaslik;
* `canonical` — bir xil sahifa bir nechta manzilda ochilsa, asosiy manzil qaysi ekanini aytadi.

### Ijtimoiy tarmoqlar uchun: Open Graph

Havola Telegram, Facebook va boshqa tarmoqlarda ulashilganda chiqadigan sarlavha, tavsif va rasm `og:` meta teglarida yoziladi:

```htm
<meta property="og:title" content="Palov retsepti">
<meta property="og:description" content="Uyda palov tayyorlash, 5 bosqichda.">
<meta property="og:image" content="https://oshxona.example.uz/rasmlar/palov.jpg">
<meta property="og:url" content="https://oshxona.example.uz/palov">
```

## Kodni tekshirish

Kodingizda xato bor-yo'qligini **W3C Validator** (`https://validator.w3.org`) tekshiradi: sahifa manzilini, faylni yoki kodni bering — u yopilmagan teglar, noto'g'ri atributlar va boshqa xatolarni ko'rsatadi.

```html
<!-- Bu kodda xato bor: uni validator ko'rsatadi -->
<p>Yopilmagan paragraf
<img src="/static/img/frontend/olma.svg">
<p>Keyingi paragraf</p>
```

Bu kodda ikkita xato: birinchi `<p>` yopilmagan va rasmda `alt` yo'q.

## Nima qilish kerak

1. Saytingizdagi hamma fayl nomlarini kichik harfli va probelsiz qiling, havolalarni ham to'g'rilang.
2. Har bir sahifa kodini chekinish bilan tartibga keltiring.
3. Hamma `<img>` larga `alt`, `width`, `height` qo'shing; pastdagi rasmlarga `loading="lazy"`.
4. Har bir sahifaga noyob `<title>` va `<meta name="description">` yozing.
5. Bitta sahifangiz kodini `https://validator.w3.org` dagi «Validate by Direct Input» bo'limiga qo'yib tekshiring va xatolarni tuzating.

## O'zingizni tekshiring

```quiz
? Qaysi yozuv toza kod qoidalariga mos?
- `<IMG SRC=rasm.jpg>`
- `<img src = "rasm.jpg">`
+ `<img src="rasm.jpg" alt="Rasm" width="200" height="100">`
- `<img src='rasm.jpg'/>`

? Fayl nomi uchun qaysi biri yaxshi?
- `Mening Sahifam.HTML`
+ `mening-sahifam.html`
- `MeningSahifam.Html`
- `mening sahifam.html`

? Sahifa pastidagi rasmni keyinroq yuklash uchun?
+ `loading="lazy"`
- `defer`
- `async="true"`
- `load="later"`

? Qidiruv natijalarida sarlavha ostidagi tavsif qaysi tegdan olinadi?
- `<title>`
- `<h1>`
+ `<meta name="description">`
- `<meta name="keywords">`

? Havola Telegram'da ulashilganda chiqadigan rasm qaysi teg bilan beriladi?
- `<link rel="icon">`
+ `<meta property="og:image">`
- `<img og="true">`
- `<meta name="image">`

? Rasmga `width` va `height` berish nima uchun foydali?
- Rasm rangli bo'ladi
+ Rasm yuklanmasdan oldin uning joyi ajratiladi, sahifa sakramaydi
- Rasm tezroq yuklab olinadi
- Rasm qidiruvda birinchi chiqadi
```

## Topshiriqlar

### 1. Kodni tozalang · Oson

Quyidagi kodni toza yozing: kichik harflar, qo'shtirnoqlar, yopilgan teglar, rasmda `alt`.

```html
<!-- Bu kodda xato bor: uni tuzating -->
<H1>Mening Sahifam</H1>
<P CLASS=matn>Salom
<IMG SRC="/static/img/frontend/avatar.svg" WIDTH=80>
```

```solution html
<h1>Mening sahifam</h1>
<p class="matn">Salom</p>
<img src="/static/img/frontend/avatar.svg" alt="Mening rasmim" width="80" height="80">
```

### 2. Chekinish · Oson

Quyidagi bir qatorli kodni chekinish bilan qayta yozing (har bir ichki daraja 2 probel).

```html
<nav><ul><li><a href="#">Bosh sahifa</a></li><li><a href="#">Darslar</a></li></ul></nav>
```

```solution html
<nav>
  <ul>
    <li><a href="#">Bosh sahifa</a></li>
    <li><a href="#">Darslar</a></li>
  </ul>
</nav>
```

### 3. SEO head · O'rtacha

«Samarqand — sayohat qo'llanmasi» sahifasi uchun `<head>` yozing: `charset`, `viewport`, 50–60 belgili `title`, 150 belgi atrofidagi `description` va `robots` (`index, follow`).

```solution html
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Samarqand — sayohat qo'llanmasi | Sayyoh</title>
  <meta name="description" content="Samarqandda nimalarni ko'rish kerak: Registon, Shohi Zinda, Bibixonim. Yo'l, narxlar va maslahatlar bitta sahifada.">
  <meta name="robots" content="index, follow">
</head>
```

### 4. Tez yuklanadigan galereya · O'rtacha

Uchta rasmli galereya yozing. Birinchi rasm sahifa tepasida — oddiy; qolgan ikkitasiga `loading="lazy"`. Hamma rasmlarda `alt`, `width`, `height`. Rasmlar: `manzara.svg`, `mushuk.svg`, `olma.svg`.

```solution html
<h2>Galereya</h2>
<img src="/static/img/frontend/manzara.svg" alt="Tog'lar manzarasi" width="240" height="150">
<img src="/static/img/frontend/mushuk.svg" alt="Mushuk" width="150" height="150" loading="lazy">
<img src="/static/img/frontend/olma.svg" alt="Olma" width="150" height="150" loading="lazy">
```

### 5. To'liq toza sahifa · Qiyin

Quyidagi talablarga to'liq javob beradigan sahifa yozing:

* doctype, `lang="uz"`, `charset`, `viewport`;
* SEO: `title`, `description`; Open Graph: `og:title`, `og:description`, `og:image`;
* `<body>` da semantik teglar: `header`, `main`, `footer`;
* bitta `<h1>`, ikkita `<h2>`;
* bitta rasm `alt`, `width`, `height` bilan;
* toza chekinish va har bir asosiy qism oldida izoh.

```solution html
<!DOCTYPE html>
<html lang="uz">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <!-- SEO -->
  <title>Maktab kutubxonasi — 45-maktab</title>
  <meta name="description" content="45-maktab kutubxonasi: ish vaqti, yangi kitoblar va kitob olish qoidalari.">
  <!-- Ijtimoiy tarmoqlar -->
  <meta property="og:title" content="Maktab kutubxonasi">
  <meta property="og:description" content="Ish vaqti, yangi kitoblar va qoidalar.">
  <meta property="og:image" content="https://maktab45.example.uz/rasmlar/kutubxona.jpg">
</head>
<body>
  <!-- Sarlavha -->
  <header>
    <h1>Maktab kutubxonasi</h1>
  </header>
  <!-- Asosiy mazmun -->
  <main>
    <h2>Ish vaqti</h2>
    <p>Dushanbadan jumagacha, 9:00 — 17:00.</p>
    <h2>Yangi kitoblar</h2>
    <img src="/static/img/frontend/manzara.svg" alt="Kutubxona javoni" width="240" height="150">
  </main>
  <!-- Pastki qism -->
  <footer>
    <p>&copy; 2026 45-maktab</p>
  </footer>
</body>
</html>
```
