---
title: head — sarlavha, favicon va meta
part: tuzilma
summary: head ichidagi elementlar — title, style, link, meta, script, base; sahifa sarlavhasi va uning ahamiyati; favicon; meta charset, viewport, description, keywords, author
minutes: 25
w3s: html_favicon html_page_title html_head
---

`<head>` — sahifa haqidagi ma'lumot: sarlavha, kodlash, tavsif, ulangan CSS va skriptlar. Bu ma'lumotlar sahifada ko'rinmaydi, lekin brauzer, qidiruv tizimlari va ijtimoiy tarmoqlar ulardan foydalanadi.

## Qoidalar

1. `<head>` `<html>` dan keyin, `<body>` dan oldin yoziladi. Uning ichida: `<title>`, `<style>`, `<link>`, `<meta>`, `<script>`, `<base>`.
2. Har bir sahifada `<title>` bo'lishi **majburiy**. U brauzer yorlig'ida, sevimlilarda va Google natijalarida ko'rinadi.
3. Sarlavha qisqa va aniq bo'lsin: sahifa mazmuni + sayt nomi, masalan «HTML darslari — Bilimdon».
4. `<meta charset="UTF-8">` — matn kodlashi. U `<head>` ning eng boshida yoziladi.
5. `<meta name="viewport" content="width=device-width, initial-scale=1.0">` — sahifa telefonda to'g'ri ko'rinishi uchun. Har bir sahifada bo'lsin.
6. Favicon — yorliqdagi kichik belgi: `<link rel="icon" href="favicon.ico">`.

## Sahifa sarlavhasi: title

```html
<!DOCTYPE html>
<html lang="uz">
<head>
  <title>Ro'yxatlar — HTML darslari — Bilimdon</title>
</head>
<body>
  <h1>Ro'yxatlar</h1>
  <p>Sarlavha sahifaning o'zida ko'rinmaydi — u brauzer yorlig'ida chiqadi.</p>
</body>
</html>
```

Sarlavha nimaga ta'sir qiladi:

* brauzer yorlig'idagi matn;
* sahifa sevimlilarga (bookmark) qo'shilganda uning nomi;
* qidiruv natijalarida ko'k havola matni — shuning uchun u sahifa mazmunini aniq aytsin.

Yaxshi va yomon sarlavha:

| Yomon | Yaxshi |
|---|---|
| «Sahifa» | «Dars jadvali — 7-A sinf» |
| «Bosh sahifa bosh sahifa bosh sahifa» | «45-maktab — Toshkent» |
| Juda uzun, 100 belgidan ortiq | 50–60 belgi |

## Favicon

Favicon — yorliqda sarlavha yonidagi kichik rasm:

```htm
<head>
  <title>Mening saytim</title>
  <link rel="icon" type="image/x-icon" href="/rasmlar/favicon.ico">
</head>
```

* `rel="icon"` — ulanayotgan fayl sayt belgisi;
* formatlar: `.ico`, `.png`, `.svg`, `.gif`;
* odatda kvadrat rasm, 16×16, 32×32 yoki 48×48 piksel;
* favicon faylini sayt ildiziga `favicon.ico` nomi bilan qo'yish ham mumkin — brauzer uni o'zi qidiradi.

Natija oynasida favicon ko'rinmaydi: u faqat butun sahifa yorliqda ochilganda ishlaydi.

## head ichidagi elementlar

| Element | Nima uchun |
|---|---|
| `<title>` | Sahifa sarlavhasi |
| `<style>` | Shu sahifaning CSS'i (7-dars) |
| `<link>` | Tashqi fayllar: CSS, favicon |
| `<meta>` | Sahifa haqida ma'lumot: kodlash, tavsif, muallif |
| `<script>` | JavaScript |
| `<base>` | Hamma nisbiy havolalar uchun asosiy manzil |

### meta teglari

```html
<!DOCTYPE html>
<html lang="uz">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="7-A sinf uchun HTML va CSS darslari">
  <meta name="keywords" content="HTML, CSS, dars, maktab">
  <meta name="author" content="Aziza Karimova">
  <title>HTML darslari</title>
</head>
<body>
  <p>Meta teglari sahifada ko'rinmaydi. O'zbekcha harflar (oʻ, gʻ, sh, ch) to'g'ri chiqyapti — bu charset tufayli.</p>
</body>
</html>
```

Sahifani avtomatik yangilash uchun yana bitta meta bor (natija oynasida ishlatmaymiz, u oynani qayta-qayta yangilaydi):

```htm
<meta http-equiv="refresh" content="30">
```

* `charset="UTF-8"` — o'zbek, rus va boshqa tillardagi harflar to'g'ri ko'rinadi;
* `viewport` — telefonda sahifa ekran kengligiga moslashadi;
* `description` — qidiruv natijalarida sarlavha ostidagi matn;
* `keywords` — kalit so'zlar (hozirgi qidiruv tizimlari deyarli e'tibor bermaydi);
* `author` — muallif;
* `http-equiv="refresh" content="30"` — sahifa har 30 soniyada yangilanadi.

### viewport nima uchun kerak

`viewport` bo'lmasa, telefon sahifani kompyuterdagi kenglikda chizadi va uni kichraytirib ko'rsatadi — matn mayda bo'lib, o'qib bo'lmaydi. `width=device-width` sahifa kengligini qurilma ekraniga tenglashtiradi, `initial-scale=1.0` — kattalashtirmasdan ochadi.

### base

`<base>` sahifadagi hamma nisbiy manzillar uchun asosiy manzilni belgilaydi. Sahifada faqat bitta `<base>` bo'ladi:

```htm
<head>
  <base href="https://www.w3schools.com/" target="_blank">
</head>
<body>
  <img src="images/html5.gif" alt="HTML5 belgisi">   <!-- https://www.w3schools.com/images/html5.gif -->
  <a href="tags/">HTML teglari</a>                    <!-- yangi yorliqda ochiladi -->
</body>
```

### head ichida style

`<head>` dagi `<style>` va `<title>` natija oynasida ham ishlaydi:

```html
<!DOCTYPE html>
<html lang="uz">
<head>
  <meta charset="UTF-8">
  <title>Uslubli sahifa</title>
  <style>
    body { font-family: Arial; background-color: #f8fafc; }
    h1 { color: #0f766e; }
  </style>
</head>
<body>
  <h1>head ichidagi uslub</h1>
  <p>Bu sahifaning uslubi head ichidagi style tegida yozilgan.</p>
</body>
</html>
```

`<head>` ni tashlab ketish mumkin — brauzer uni o'zi qo'shadi. Lekin `<title>`, `charset` va `viewport` uchun u baribir kerak, shuning uchun doim yozing.

## Nima qilish kerak

1. Saytingizning har bir sahifasiga aniq `<title>` yozing: «Sahifa nomi — Sayt nomi».
2. Hamma sahifalar `<head>` iga `charset` va `viewport` meta teglarini qo'shing.
3. Bosh sahifaga `description` va `author` meta teglarini yozing.
4. Kichik kvadrat rasm tayyorlang (masalan, 32×32 PNG) va uni favicon qilib ulang.
5. Saytni brauzerda ochib, yorliqda sarlavha va favicon chiqqanini tekshiring.

## O'zingizni tekshiring

```quiz
? `<title>` qayerda ko'rinadi?
- Sahifaning eng tepasida, katta harflarda
+ Brauzer yorlig'ida va qidiruv natijalarida
- Sahifaning pastida
- Faqat sahifa kodida

? Matn kodlashini belgilaydigan teg qaysi?
+ `<meta charset="UTF-8">`
- `<meta name="author">`
- `<link rel="charset">`
- `<base charset>`

? Sahifa telefonda to'g'ri ko'rinishi uchun qaysi meta?
- `description`
- `keywords`
+ `viewport`
- `refresh`

? Favicon qanday ulanadi?
- `<img src="favicon.ico">`
+ `<link rel="icon" href="favicon.ico">`
- `<meta name="icon" content="favicon.ico">`
- `<icon src="favicon.ico">`

? Qidiruv natijalarida sarlavha ostidagi tavsif qayerdan olinadi?
- `<title>` dan
+ `<meta name="description">` dan
- `<h1>` dan
- `<base>` dan

? Sahifada nechta `<base>` bo'lishi mumkin?
+ Faqat bitta
- Ikkita
- Istalgancha
- Har bir havola uchun bittadan
```

## Topshiriqlar

### 1. To'g'ri sarlavha · Oson

To'liq HTML hujjat yozing: `lang="uz"`, `<head>` da `charset` va «Kutubxona — 45-maktab» sarlavhasi, `<body>` da `h1` va paragraf.

```solution html
<!DOCTYPE html>
<html lang="uz">
<head>
  <meta charset="UTF-8">
  <title>Kutubxona — 45-maktab</title>
</head>
<body>
  <h1>Maktab kutubxonasi</h1>
  <p>Kutubxona har kuni soat 9:00 dan 17:00 gacha ishlaydi.</p>
</body>
</html>
```

### 2. Meta teglari · Oson

`<head>` qismini yozing: `charset`, `viewport`, `description` («Toshkentdagi 45-maktab sayti»), `author` («Maktab ma'muriyati») va sarlavha.

```solution html
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Toshkentdagi 45-maktab sayti">
  <meta name="author" content="Maktab ma'muriyati">
  <title>45-maktab</title>
</head>
```

### 3. Xatolarni tuzating · O'rtacha

Quyidagi kodda `<head>` bilan bog'liq to'rtta xato bor: sarlavha `<body>` da, `charset` oxirida, `viewport` yo'q va favicon `<img>` bilan qo'yilgan. Tuzating.

```html
<!-- Bu kodda xato bor: uni tuzating -->
<!DOCTYPE html>
<html lang="uz">
<head>
  <style> body { font-family: Arial; } </style>
  <meta charset="UTF-8">
</head>
<body>
  <title>Yangiliklar</title>
  <img src="favicon.ico" alt="belgi">
  <h1>Yangiliklar</h1>
</body>
</html>
```

```solution html
<!DOCTYPE html>
<html lang="uz">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Yangiliklar</title>
  <link rel="icon" href="favicon.ico">
  <style> body { font-family: Arial; } </style>
</head>
<body>
  <h1>Yangiliklar</h1>
</body>
</html>
```

### 4. Sarlavhalarni yaxshilang · O'rtacha

Jadval yozing: chap ustunda yomon sarlavha, o'ng ustunda uning yaxshilangan varianti. Kamida 3 ta qator: «Sahifa», «Yangi», «Bosh sahifa».

```solution html
<style>
  table, th, td { border: 1px solid gray; border-collapse: collapse; padding: 6px; }
</style>
<table>
  <tr><th>Yomon</th><th>Yaxshi</th></tr>
  <tr><td>Sahifa</td><td>Dars jadvali — 7-A sinf</td></tr>
  <tr><td>Yangi</td><td>Yangi o'quv yili e'loni — 45-maktab</td></tr>
  <tr><td>Bosh sahifa</td><td>45-maktab — Toshkent, Yunusobod</td></tr>
</table>
```

### 5. To'liq shablon · Qiyin

Sayt sahifalari uchun shablon yozing. `<head>` da: `charset`, `viewport`, `description`, `author`, sarlavha, favicon (`/rasmlar/belgi.png`, `type="image/png"`), tashqi CSS (`/css/style.css`) va ichki `<style>` (fon rangi). `<body>` da `h1` va paragraf. `<head>` dagi har bir guruh oldidan izoh.

```solution html
<!DOCTYPE html>
<html lang="uz">
<head>
  <!-- Kodlash va telefon uchun -->
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <!-- Qidiruv tizimlari uchun -->
  <meta name="description" content="7-A sinf o'quvchilarining veb sahifasi">
  <meta name="author" content="7-A sinf">
  <title>Bosh sahifa — 7-A sinf</title>
  <!-- Sayt belgisi -->
  <link rel="icon" type="image/png" href="/rasmlar/belgi.png">
  <!-- Uslublar -->
  <link rel="stylesheet" href="/css/style.css">
  <style>
    body { background-color: #f1f5f9; }
  </style>
</head>
<body>
  <h1>7-A sinf sahifasi</h1>
  <p>Xush kelibsiz!</p>
</body>
</html>
```
