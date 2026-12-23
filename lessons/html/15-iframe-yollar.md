---
title: iframe, JavaScript va fayl yo'llari
part: tuzilma
summary: iframe — sahifa ichida boshqa sahifa, o'lcham, chegara, havola nishoni; script va noscript; mutlaq va nisbiy fayl yo'llari — papka, yuqori papka, sayt ildizi
minutes: 25
w3s: html_iframe html_scripts html_filepaths
---

`<iframe>` sahifa ichida boshqa sahifani ko'rsatadi. `<script>` sahifaga JavaScript qo'shadi. Fayl yo'llari esa rasm, CSS, skript va boshqa sahifalarni qayerdan olishni ko'rsatadi.

## Qoidalar

1. `<iframe src="manzil" title="tavsif"></iframe>` — sahifa ichida boshqa sahifa. `title` ekran o'qish dasturlari uchun kerak.
2. iframe o'lchami `width`/`height` atributlari yoki CSS bilan beriladi; chegarasi CSS `border` bilan o'zgaradi.
3. Havola iframe ichida ochilishi uchun havolaning `target` qiymati iframe'ning `name` qiymatiga teng bo'ladi.
4. JavaScript `<script>` tegi ichida yoki alohida `.js` faylda yoziladi: `<script src="app.js"></script>`.
5. `<noscript>` ichidagi matn faqat JavaScript o'chirilgan brauzerda ko'rinadi.
6. Fayl yo'li mutlaq (`https://...`) yoki nisbiy (`rasm.jpg`, `rasmlar/rasm.jpg`, `../rasm.jpg`, `/rasmlar/rasm.jpg`) bo'ladi. O'z saytingiz fayllari uchun nisbiy yo'l ishlatiladi.

## iframe

```html
<iframe src="https://www.w3schools.com" title="W3Schools sayti" width="100%" height="200"></iframe>
```

Ba'zi saytlar (masalan, Google) o'zini iframe ichida ochishga ruxsat bermaydi — bunda iframe bo'sh yoki xato bilan chiqadi.

### iframe o'lchami va chegarasi

```html
<iframe src="https://www.w3schools.com" title="Chegarasiz iframe" style="width: 300px; height: 150px; border: none;"></iframe>
<iframe src="https://www.w3schools.com" title="Qizil chegarali iframe" style="width: 300px; height: 150px; border: 3px solid red;"></iframe>
```

* `border: none` — chegarani olib tashlaydi;
* `border: 3px solid red` — 3 piksel qizil chegara.

### Havolani iframe ichida ochish

Havolaning `target` qiymati iframe'ning `name` qiymatiga teng bo'lsa, sahifa iframe ichida ochiladi:

```html
<iframe src="about:blank" name="oyna" title="Havolalar ochiladigan oyna" style="width: 100%; height: 180px;"></iframe>
<p>
  <a href="https://www.w3schools.com/html/" target="oyna">HTML darsligi</a> |
  <a href="https://www.w3schools.com/css/" target="oyna">CSS darsligi</a>
</p>
```

`about:blank` — bo'sh sahifa.

YouTube videolari ham iframe orqali joylanadi (24-dars).

## JavaScript: script va noscript

HTML sahifa tuzilishini, CSS ko'rinishini, **JavaScript** esa harakatini belgilaydi: tugma bosilganda nimadir o'zgarishi, hisob-kitob, ma'lumot yuklash. JavaScript `<script>` tegi ichida yoziladi.

Quyidagi misollar natija oynasida ishlamaydi (bu yerda skriptlar o'chirilgan) — kodni ko'rib, tushunib oling:

```htm
<p id="salom">Bu matn o'zgaradi.</p>
<script>
  document.getElementById("salom").innerHTML = "Salom, JavaScript!";
</script>
```

* `document.getElementById("salom")` — `id="salom"` bo'lgan elementni topadi;
* `.innerHTML = "..."` — uning ichidagi matnni almashtiradi.

JavaScript uslubni ham, atributni ham o'zgartira oladi:

```htm
<script>
  document.getElementById("salom").style.color = "red";
  document.getElementById("rasm").src = "yangi-rasm.jpg";
</script>
```

Katta skriptlar alohida faylda yoziladi va `src` bilan ulanadi:

```htm
<script src="js/app.js"></script>
<noscript>Brauzeringizda JavaScript o'chirilgan. Sahifaning ba'zi qismlari ishlamaydi.</noscript>
```

`<noscript>` — JavaScript ishlamaganda ko'rinadigan matn.

## Fayl yo'llari

Fayl yo'li — fayl saytning qaysi joyida turganini ko'rsatadi. U `<img src>`, `<a href>`, `<link href>`, `<script src>` da ishlatiladi.

Misol uchun saytning tuzilishi shunday bo'lsin:

```text
mening-saytim/
├── index.html
├── about.html
├── rasmlar/
│   └── logo.png
└── darslar/
    ├── html.html
    └── css.html
```

| Yo'l | Ma'nosi |
|---|---|
| `logo.png` | Joriy sahifa bilan **bir papkada** |
| `rasmlar/logo.png` | Joriy papkadagi `rasmlar` papkasida |
| `../logo.png` | Bir **yuqori** papkada (`..` — ota papka) |
| `/rasmlar/logo.png` | Sayt **ildizidagi** `rasmlar` papkasida |
| `https://example.uz/logo.png` | Mutlaq yo'l: boshqa saytda yoki to'liq manzil |

Har bir sahifadan logo rasmiga yo'l:

```htm
<!-- index.html dan -->
<img src="rasmlar/logo.png" alt="Logo">

<!-- darslar/html.html dan: avval bir papka yuqoriga chiqiladi -->
<img src="../rasmlar/logo.png" alt="Logo">

<!-- istalgan sahifadan: sayt ildizidan boshlab -->
<img src="/rasmlar/logo.png" alt="Logo">
```

Bu kursdagi rasmlar ham ildizdan boshlanadigan yo'l bilan yozilgan:

```html
<img src="/static/img/frontend/olma.svg" alt="Olma" width="80" height="80">
```

Nisbiy yo'llarning foydasi: saytni boshqa kompyuterga yoki serverga ko'chirsangiz ham, havolalar buzilmaydi.

!!! note "Yo'l `/` bilan boshlansa"
    Kompyuterda faylni to'g'ridan-to'g'ri (ikki marta bosib) ochganda `/rasmlar/logo.png` diskning ildizini bildiradi va rasm topilmaydi. Bunday yo'llar sayt serverda ishlaganda to'g'ri ishlaydi. Kompyuterda sinash uchun `rasmlar/logo.png` yoki `../rasmlar/logo.png` ishlating.

## Nima qilish kerak

1. Saytingizda `rasmlar`, `css` va `darslar` papkalarini yarating.
2. Rasmlarni `rasmlar` ga, `styles.css` ni `css` ga ko'chiring va `index.html` dagi yo'llarni to'g'rilang.
3. `darslar` papkasida yangi sahifa yarating va undan bosh sahifaga `../index.html` bilan havola qiling.
4. Shu sahifada CSS faylni `../css/styles.css` bilan ulang.
5. Bosh sahifaga iframe qo'shing va menyudagi havolalar shu iframe ichida ochilsin.

## O'zingizni tekshiring

```quiz
? Sahifa ichida boshqa sahifani ko'rsatadigan teg qaysi?
- `<frame>`
+ `<iframe>`
- `<embed>`
- `<page>`

? Havola iframe ichida ochilishi uchun nima kerak?
- Havolada `src` atributi
+ Havolaning `target` qiymati iframe'ning `name` qiymatiga teng bo'lishi
- iframe'ning `id` qiymati `_blank` bo'lishi
- Hech narsa, havola o'zi iframe'da ochiladi

? `../rasm.jpg` yo'li nimani bildiradi?
- Shu papkadagi rasm
+ Bir yuqori papkadagi rasm
- Sayt ildizidagi rasm
- Boshqa saytdagi rasm

? `<noscript>` ichidagi matn qachon ko'rinadi?
- Har doim
+ JavaScript o'chirilgan bo'lsa
- Sahifa yuklanayotganda
- Hech qachon

? Tashqi JavaScript fayl qanday ulanadi?
- `<link href="app.js">`
+ `<script src="app.js"></script>`
- `<js src="app.js">`
- `<script href="app.js">`

? `/rasmlar/logo.png` yo'li qayerdan boshlanadi?
- Joriy papkadan
- Ota papkadan
+ Sayt ildizidan
- Boshqa saytdan
```

## Topshiriqlar

### 1. Oddiy iframe · Oson

`https://www.w3schools.com/css/` sahifasini iframe'da ko'rsating: kengligi 100%, balandligi 250, `title` bilan, chegarasi 2px kulrang.

```solution html
<iframe src="https://www.w3schools.com/css/" title="W3Schools CSS darsligi" width="100%" height="250" style="border: 2px solid gray;"></iframe>
```

### 2. Yo'llarni toping · Oson

Sayt tuzilishi: `index.html`, `rasmlar/mushuk.jpg`, `sahifalar/hayvonlar.html`. Ikkita `<img>` tegi yozing: biri `index.html` uchun, ikkinchisi `hayvonlar.html` uchun — ikkalasi ham `mushuk.jpg` ni ko'rsatsin (nisbiy yo'l bilan). Har bir tegdan oldin HTML izohi bilan u qaysi faylda ekanini yozing.

```solution html
<!-- index.html ichida -->
<img src="rasmlar/mushuk.jpg" alt="Mushuk">
<!-- sahifalar/hayvonlar.html ichida -->
<img src="../rasmlar/mushuk.jpg" alt="Mushuk">
```

### 3. Iframe menyusi · O'rtacha

`name="korish"` li iframe yasang (balandligi 200). Uning ustida uchta havola bo'lsin: W3Schools'ning HTML, CSS va JavaScript (`https://www.w3schools.com/js/`) bo'limlari — hammasi shu iframe ichida ochilsin.

```solution html
<p>
  <a href="https://www.w3schools.com/html/" target="korish">HTML</a> |
  <a href="https://www.w3schools.com/css/" target="korish">CSS</a> |
  <a href="https://www.w3schools.com/js/" target="korish">JavaScript</a>
</p>
<iframe src="about:blank" name="korish" title="Darslik oynasi" style="width: 100%; height: 200px;"></iframe>
```

### 4. Yo'l jadvali · O'rtacha

Jadval yozing: birinchi ustunda fayl yo'li, ikkinchisida uning ma'nosi. Kamida 4 ta qator: shu papka, ichki papka, yuqori papka, sayt ildizi.

```solution html
<style>
  table, th, td { border: 1px solid gray; border-collapse: collapse; padding: 6px; }
</style>
<table>
  <tr><th>Yo'l</th><th>Ma'nosi</th></tr>
  <tr><td>rasm.jpg</td><td>Shu papkada</td></tr>
  <tr><td>rasmlar/rasm.jpg</td><td>Ichki rasmlar papkasida</td></tr>
  <tr><td>../rasm.jpg</td><td>Bir yuqori papkada</td></tr>
  <tr><td>/rasm.jpg</td><td>Sayt ildizida</td></tr>
</table>
```

### 5. Kichik sayt tuzilishi · Qiyin

Sayt tuzilishi:

```text
sayt/
├── index.html
├── css/style.css
├── js/app.js
├── rasmlar/logo.png
└── blog/
    └── birinchi.html
```

`blog/birinchi.html` faylining to'liq HTML kodini yozing: `<head>` da CSS ulangan, `<body>` da logo rasmi, bosh sahifaga qaytish havolasi, `<noscript>` ogohlantirishi va oxirida JavaScript fayli ulangan bo'lsin. Hamma yo'llar nisbiy. (Yechimda `<script>` bor, shuning uchun u natija oynasisiz ko'rsatiladi.)

```solution htm
<!DOCTYPE html>
<html lang="uz">
<head>
  <title>Birinchi maqola</title>
  <link rel="stylesheet" href="../css/style.css">
</head>
<body>
  <img src="../rasmlar/logo.png" alt="Sayt logotipi">
  <h1>Birinchi maqola</h1>
  <p><a href="../index.html">Bosh sahifaga qaytish</a></p>
  <noscript>JavaScript o'chirilgan: sahifaning ba'zi qismlari ishlamaydi.</noscript>
  <script src="../js/app.js"></script>
</body>
</html>
```
