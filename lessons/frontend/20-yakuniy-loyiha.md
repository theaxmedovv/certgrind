---
title: Yakuniy loyiha — shaxsiy sahifa
part: loyiha
summary: O'rganilganlarning hammasini bitta loyihada birlashtiramiz — fayllar tuzilishi, CSS o'zgaruvchilari, sarlavha va menyu, hero bo'limi, kartochkalar to'ri, aloqa formasi, moslashuvchanlik va internetga joylash
minutes: 60
---

Tabriklaymiz — siz HTML va CSS'ning barcha asosiy mavzularini o'tdingiz! Endi ularni bitta **haqiqiy loyihada** birlashtiramiz: o'zingiz haqingizdagi shaxsiy sahifa (portfolio). Bunday sahifa o'qishga kirishda, tanlovlarda yoki birinchi ishga joylashishda «men nima qila olaman» degan savolga eng yaxshi javob bo'ladi.

Bu darsda sahifani **bo'lakma-bo'lak** quramiz. Har bir bo'lak — oldingi darslardagi mavzu. Har bir misolni o'zgartirib ko'ring, keyin o'z sahifangizga ko'chiring.

## Qoidalar

1. Loyiha papkasi tartibli bo'lsin: `index.html`, `css/style.css`, `img/` papkasi. Fayl nomlarida probel va katta harf ishlatmang.
2. HTML — faqat mazmun va tuzilma, CSS — faqat ko'rinish. `style` atributi va `<font>` kabi eski teglar ishlatilmaydi.
3. Sahifa semantik teglar bilan quriladi: `header`, `nav`, `main`, `section`, `footer`; har bir bo'limda sarlavha bor.
4. Ranglar, shriftlar va masofalar CSS o'zgaruvchilarida (`:root`) saqlanadi — o'zgartirish kerak bo'lsa, bitta joyda o'zgartirasiz.
5. CSS boshida umumiy qoidalar: `box-sizing: border-box`, `margin: 0`, `img { max-width: 100%; }`.
6. Joylashuv: bir qator yoki ustun — Flexbox, to'r — Grid. Ikkalasi ham `gap` bilan.
7. Mobile-first: avval telefon uchun, keyin `@media (min-width: ...)`. Har bir rasmda `alt`, har bir maydonda `<label>`.
8. Topshirishdan oldin tekshiring: [validator.w3.org](https://validator.w3.org/) — HTML xatolari, DevTools — telefon ko'rinishi.

## Loyiha tuzilishi

```text
mening-saytim/
├── index.html
├── css/
│   └── style.css
└── img/
    ├── avatar.jpg
    └── loyiha-1.jpg
```

`index.html` ning skeleti — o'rganganlarimiz hammasi shu yerda:

```htm
<!DOCTYPE html>
<html lang="uz">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Aziz Karimov — shaxsiy sahifa</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>
  <header>...logotip va menyu...</header>
  <main>
    <section id="men-haqimda">...hero...</section>
    <section id="loyihalar">...kartochkalar...</section>
    <section id="aloqa">...forma...</section>
  </main>
  <footer>...</footer>
</body>
</html>
```

## 1-qadam: o'zgaruvchilar va umumiy qoidalar

`style.css` ning boshi. Sahifaning butun «dizayn tizimi» shu bir necha qatorda:

```css
:root {
  --asosiy: #4f46e5;       /* asosiy rang: tugmalar, havolalar */
  --asosiy-toq: #3730a3;
  --matn: #1f2937;
  --kulrang: #6b7280;
  --fon: #f8fafc;
  --radius: 14px;
  --shrift: "Inter", Arial, sans-serif;
}

*, *::before, *::after { box-sizing: border-box; }
body { margin: 0; font-family: var(--shrift); color: var(--matn); background-color: var(--fon); line-height: 1.6; }
img { max-width: 100%; height: auto; display: block; }
.konteyner { max-width: 1000px; margin: 0 auto; padding: 0 16px; }
```

## 2-qadam: sarlavha va menyu (Flexbox, sticky)

```html
<style>
  :root { --asosiy: #4f46e5; --matn: #1f2937; }
  body { margin: 0; font-family: Arial, sans-serif; }
  header { position: sticky; top: 0; background-color: white; border-bottom: 1px solid #e5e7eb; }
  .ichki { display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px; max-width: 1000px; margin: 0 auto; padding: 12px 16px; }
  .logo { font-weight: 800; font-size: 20px; color: var(--asosiy); text-decoration: none; }
  nav { display: flex; gap: 16px; }
  nav a { color: var(--matn); text-decoration: none; }
  nav a:hover { color: var(--asosiy); }
</style>
<header>
  <div class="ichki">
    <a class="logo" href="#">Aziz.dev</a>
    <nav>
      <a href="#men-haqimda">Men haqimda</a>
      <a href="#loyihalar">Loyihalar</a>
      <a href="#aloqa">Aloqa</a>
    </nav>
  </div>
</header>
```

## 3-qadam: hero bo'limi (Grid, media query)

«Hero» — sahifaning birinchi ko'rinadigan, eng katta bo'limi: kimsiz va nima qilasiz.

```html
<style>
  :root { --asosiy: #4f46e5; }
  body { margin: 0; font-family: Arial, sans-serif; }
  .hero { display: grid; gap: 20px; align-items: center; padding: 24px 16px; background-color: #eef2ff; }
  .hero img { width: 140px; height: 140px; border-radius: 50%; border: 4px solid white; }
  .hero h1 { font-size: clamp(1.75rem, 5vw, 2.75rem); margin: 0; line-height: 1.2; }
  .hero h1 span { color: var(--asosiy); }
  .hero p { color: #4b5563; margin: 8px 0 16px; }
  .tugma { display: inline-block; padding: 10px 22px; background-color: var(--asosiy); color: white; text-decoration: none; border-radius: 999px; transition: transform 0.2s ease, background-color 0.2s ease; }
  .tugma:hover { transform: translateY(-2px); background-color: #3730a3; }
  @media (min-width: 560px) {
    .hero { grid-template-columns: auto 1fr; }
  }
</style>
<section class="hero" id="men-haqimda">
  <img src="/static/img/frontend/avatar.svg" alt="Aziz Karimov surati">
  <div>
    <h1>Salom, men <span>Aziz</span></h1>
    <p>9-sinf o'quvchisi va boshlovchi frontend dasturchi. HTML, CSS va dizaynni yaxshi ko'raman.</p>
    <a class="tugma" href="#aloqa">Bog'lanish</a>
  </div>
</section>
```

## 4-qadam: loyihalar kartochkalari (Grid, transition)

```html
<style>
  body { margin: 0; font-family: Arial, sans-serif; }
  .bolim { padding: 24px 16px; }
  .bolim h2 { margin-top: 0; }
  .kartalar { display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); gap: 14px; }
  .karta { background-color: white; border: 1px solid #e5e7eb; border-radius: 14px; overflow: hidden; transition: transform 0.25s ease, box-shadow 0.25s ease; }
  .karta:hover { transform: translateY(-6px); box-shadow: 0 12px 24px rgba(0, 0, 0, 0.12); }
  .karta img { width: 100%; aspect-ratio: 16 / 10; object-fit: cover; background-color: #f1f5f9; }
  .karta div { padding: 12px; }
  .karta h3 { margin: 0 0 4px; font-size: 1.05rem; }
  .karta p { margin: 0; color: #6b7280; font-size: 14px; }
  .teg { display: inline-block; margin-top: 8px; padding: 2px 8px; border-radius: 999px; background-color: #eef2ff; color: #4f46e5; font-size: 12px; }
</style>
<section class="bolim" id="loyihalar">
  <h2>Loyihalarim</h2>
  <div class="kartalar">
    <article class="karta">
      <img src="/static/img/frontend/olma.svg" alt="Meva do'koni sahifasi">
      <div><h3>Meva do'koni</h3><p>Mahsulotlar kartochkalari va narxlar</p><span class="teg">Grid</span></div>
    </article>
    <article class="karta">
      <img src="/static/img/frontend/mushuk.svg" alt="Mushuklar haqida blog">
      <div><h3>Mushuklar blogi</h3><p>Maqolalar va rasmlar galereyasi</p><span class="teg">Flexbox</span></div>
    </article>
    <article class="karta">
      <img src="/static/img/frontend/manzara.svg" alt="Sayohat sahifasi">
      <div><h3>Sayohat</h3><p>O'zbekistonning go'zal joylari</p><span class="teg">Media query</span></div>
    </article>
  </div>
</section>
```

## 5-qadam: aloqa formasi va pastki qism

```html
<style>
  body { margin: 0; font-family: Arial, sans-serif; }
  .aloqa { padding: 24px 16px; }
  .aloqa h2 { margin-top: 0; }
  form { display: grid; gap: 12px; max-width: 460px; }
  label { display: grid; gap: 4px; font-weight: bold; font-size: 14px; }
  input, textarea { padding: 10px; border: 2px solid #e5e7eb; border-radius: 10px; font: inherit; font-weight: normal; }
  input:focus, textarea:focus { border-color: #4f46e5; outline: none; }
  button { justify-self: start; padding: 10px 22px; border: 0; border-radius: 999px; background-color: #4f46e5; color: white; font: inherit; cursor: pointer; }
  footer { padding: 16px; background-color: #1f2937; color: #d1d5db; text-align: center; font-size: 14px; }
</style>
<section class="aloqa" id="aloqa">
  <h2>Aloqa</h2>
  <form action="/xabar" method="post">
    <label>Ismingiz <input type="text" name="ism" required></label>
    <label>Email <input type="email" name="email" required></label>
    <label>Xabar <textarea name="xabar" rows="3"></textarea></label>
    <button type="submit">Yuborish</button>
  </form>
</section>
<footer>© 2026 Aziz Karimov · HTML va CSS bilan yasalgan</footer>
```

Formani to'ldirib **Yuborish** ni bosing — natija oynasi qanday ma'lumot yuborilishini ko'rsatadi.

## 6-qadam: sahifani internetga joylash

Sahifa tayyor bo'lgach, uni bepul joylab, havolasini do'stlaringizga yuborishingiz mumkin:

1. [github.com](https://github.com) da hisob oching va yangi repozitoriy yarating, masalan `mening-saytim`.
2. **Add file → Upload files** orqali `index.html`, `css` va `img` papkalarini yuklang.
3. **Settings → Pages** bo'limida **Branch: main** ni tanlab, **Save** ni bosing.
4. Bir-ikki daqiqadan so'ng sahifangiz `https://foydalanuvchi-nomi.github.io/mening-saytim/` manzilida ochiladi.

!!! tip "Keyingi qadam"
    HTML va CSS — sahifaning skeleti va kiyimi. Sahifani «jonlantirish» — tugma bosilganda nimadir sodir bo'lishi, ma'lumotlarni hisoblash — **JavaScript** ning ishi. Python darslarida o'rgangan o'zgaruvchilar, shartlar va sikllar u yerda ham xuddi shunday ishlaydi.

## Nima qilish kerak

1. Kompyuteringizda `mening-saytim` papkasini, uning ichida `index.html`, `css/style.css` va `img/` ni yarating.
2. `index.html` ga skeletni yozing va `style.css` ni ulang.
3. `style.css` boshiga o'zgaruvchilar va umumiy qoidalarni yozing (1-qadam).
4. Sarlavha va menyuni, keyin hero bo'limini qo'shing (2–3-qadamlar) — matnni o'zingiz haqingizda yozing.
5. Kamida 3 ta loyiha kartochkasini qo'shing (bu kursdagi topshiriqlaringiz ham loyiha!).
6. Aloqa formasi va pastki qismni qo'shing.
7. Sahifani 375px, 768px va 1280px kengliklarda tekshiring, xatolarni validator.w3.org da tekshiring.
8. Sahifani GitHub Pages'ga joylang va havolasini ustozingizga yuboring.

## O'zingizni tekshiring

```quiz
? CSS fayli qayerda ulanadi?
- `<body>` ning oxirida, `<script>` bilan
+ `<head>` ichida, `<link rel="stylesheet" href="...">` bilan
- `<footer>` ichida
- `<title>` ichida

? CSS o'zgaruvchisi qanday e'lon qilinadi va ishlatiladi?
- `$rang: red;` va `color: $rang;`
+ `:root { --rang: red; }` va `color: var(--rang);`
- `let rang = red;` va `color: rang;`
- `@rang: red;` va `color: @rang;`

? Sahifa sarlavhasidagi logotipni chapga, menyuni o'ngga qo'yish uchun eng qulay usul?
+ `display: flex; justify-content: space-between;`
- `position: absolute;` bilan ikkalasini joylash
- `text-align: right;`
- `<table>` ichiga qo'yish

? Menyudagi `<a href="#aloqa">` havolasi bosilganda nima bo'ladi?
- Yangi sahifa ochiladi
+ Sahifa `id="aloqa"` bo'lgan elementgacha aylanadi
- Forma yuboriladi
- Hech narsa

? `* { box-sizing: border-box; }` nima uchun yoziladi?
- Hamma elementga chegara qo'shish uchun
+ `width` ichiga `padding` va `border` ham kirishi uchun — o'lchamlarni hisoblash oson bo'ladi
- Elementlarni yashirish uchun
- Sahifani markazga qo'yish uchun

? Sahifa telefonda ham yaxshi ko'rinishi uchun qaysi biri **shart emas**?
- Viewport meta tegi
- `img { max-width: 100%; }`
- Media query yoki moslashuvchan to'r
+ Sahifada animatsiya bo'lishi
```

## Topshiriqlar

### 1. O'zgaruvchilar · Oson

Ranglarni `:root` ichida o'zgaruvchiga oling (`--asosiy`, `--fon`, `--matn`) va qoidalarda `var()` bilan ishlating. Keyin `--asosiy` ni o'zgartirib, hamma joy birdaniga o'zgarishini tekshiring.

```html
<div class="blok">
  <h2>Sarlavha</h2>
  <p>Oddiy matn</p>
  <a class="tugma" href="#">Tugma</a>
</div>
```

```solution html
<style>
  :root {
    --asosiy: #0d9488;
    --fon: #f0fdfa;
    --matn: #134e4a;
  }
  .blok {
    padding: 20px;
    background-color: var(--fon);
    color: var(--matn);
    font-family: Arial, sans-serif;
  }
  .blok h2 { color: var(--asosiy); }
  .tugma {
    display: inline-block;
    padding: 8px 16px;
    background-color: var(--asosiy);
    color: white;
    text-decoration: none;
    border-radius: 8px;
  }
</style>
<div class="blok">
  <h2>Sarlavha</h2>
  <p>Oddiy matn</p>
  <a class="tugma" href="#">Tugma</a>
</div>
```

### 2. Ko'nikmalar ro'yxati · Oson

«Ko'nikmalarim» bo'limini yasang: sarlavha va teglar ko'rinishidagi ko'nikmalar (`flex`, `flex-wrap`, `gap`, yumaloq burchaklar, och fon).

```html
<section class="konikmalar">
  <h2>Ko'nikmalarim</h2>
  <ul>
    <li>HTML</li>
    <li>CSS</li>
    <li>Flexbox</li>
    <li>Grid</li>
    <li>Python</li>
    <li>Figma</li>
  </ul>
</section>
```

```solution html
<style>
  .konikmalar { font-family: Arial, sans-serif; }
  .konikmalar ul {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    list-style: none;
    padding: 0;
  }
  .konikmalar li {
    padding: 6px 14px;
    background-color: #eef2ff;
    color: #4338ca;
    border-radius: 999px;
    font-weight: bold;
  }
</style>
<section class="konikmalar">
  <h2>Ko'nikmalarim</h2>
  <ul>
    <li>HTML</li>
    <li>CSS</li>
    <li>Flexbox</li>
    <li>Grid</li>
    <li>Python</li>
    <li>Figma</li>
  </ul>
</section>
```

### 3. Hero bo'limi · O'rtacha

O'zingiz haqingizda hero bo'limini yasang: telefonda rasm va matn ustma-ust va markazda; 560px va undan keng ekranda yonma-yon (Grid, `auto 1fr`) va chapga tekislangan. Rasm doira shaklida, sarlavha `clamp()` bilan, «Bog'lanish» tugmasi silliq hover effekti bilan.

```html
<section class="hero">
  <img src="/static/img/frontend/avatar.svg" alt="Mening suratim">
  <div>
    <h1>Salom, men Madina</h1>
    <p>Rasm chizishni va chiroyli saytlar yasashni yaxshi ko'raman.</p>
    <a class="tugma" href="#aloqa">Bog'lanish</a>
  </div>
</section>
```

```solution html
<style>
  .hero {
    display: grid;
    gap: 16px;
    justify-items: center;
    text-align: center;
    padding: 24px 16px;
    background-color: #fdf2f8;
    font-family: Arial, sans-serif;
  }
  .hero img {
    width: 120px;
    height: 120px;
    border-radius: 50%;
  }
  .hero h1 {
    font-size: clamp(1.75rem, 5vw, 2.5rem);
    margin: 0;
  }
  .tugma {
    display: inline-block;
    padding: 10px 20px;
    background-color: #db2777;
    color: white;
    text-decoration: none;
    border-radius: 999px;
    transition: background-color 0.2s ease, transform 0.2s ease;
  }
  .tugma:hover {
    background-color: #be185d;
    transform: translateY(-2px);
  }
  @media (min-width: 560px) {
    .hero {
      grid-template-columns: auto 1fr;
      justify-items: start;
      align-items: center;
      text-align: left;
    }
  }
</style>
<section class="hero">
  <img src="/static/img/frontend/avatar.svg" alt="Mening suratim">
  <div>
    <h1>Salom, men Madina</h1>
    <p>Rasm chizishni va chiroyli saytlar yasashni yaxshi ko'raman.</p>
    <a class="tugma" href="#aloqa">Bog'lanish</a>
  </div>
</section>
```

### 4. Loyihalar to'ri · O'rtacha

Uchta loyiha kartochkasidan iborat moslashuvchan to'r yasang: `repeat(auto-fit, minmax(180px, 1fr))`, kartochka ichida rasm (16:10 nisbat, `object-fit: cover`), sarlavha, qisqa izoh va «Ko'rish →» havolasi. Kartochka hover'da ko'tarilsin va soyasi kattalashsin.

```html
<div class="loyihalar">
  <article class="karta">
    <img src="/static/img/frontend/olma.svg" alt="Do'kon sahifasi">
    <h3>Do'kon</h3>
    <p>Mevalar do'koni uchun sahifa</p>
    <a href="#">Ko'rish →</a>
  </article>
  <article class="karta">
    <img src="/static/img/frontend/manzara.svg" alt="Sayohat sahifasi">
    <h3>Sayohat</h3>
    <p>Tog'lar haqida sahifa</p>
    <a href="#">Ko'rish →</a>
  </article>
  <article class="karta">
    <img src="/static/img/frontend/mushuk.svg" alt="Blog sahifasi">
    <h3>Blog</h3>
    <p>Uy hayvonlari haqida blog</p>
    <a href="#">Ko'rish →</a>
  </article>
</div>
```

```solution html
<style>
  .loyihalar {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
    gap: 14px;
    font-family: Arial, sans-serif;
  }
  .karta {
    padding-bottom: 14px;
    border: 1px solid #e5e7eb;
    border-radius: 14px;
    overflow: hidden;
    transition: transform 0.25s ease, box-shadow 0.25s ease;
  }
  .karta:hover {
    transform: translateY(-6px);
    box-shadow: 0 12px 24px rgba(0, 0, 0, 0.12);
  }
  .karta img {
    display: block;
    width: 100%;
    aspect-ratio: 16 / 10;
    object-fit: cover;
    background-color: #f1f5f9;
  }
  .karta h3,
  .karta p,
  .karta a {
    margin: 8px 14px 0;
  }
  .karta p { color: #6b7280; }
  .karta a {
    display: inline-block;
    color: #4f46e5;
    font-weight: bold;
    text-decoration: none;
  }
</style>
<div class="loyihalar">
  <article class="karta">
    <img src="/static/img/frontend/olma.svg" alt="Do'kon sahifasi">
    <h3>Do'kon</h3>
    <p>Mevalar do'koni uchun sahifa</p>
    <a href="#">Ko'rish →</a>
  </article>
  <article class="karta">
    <img src="/static/img/frontend/manzara.svg" alt="Sayohat sahifasi">
    <h3>Sayohat</h3>
    <p>Tog'lar haqida sahifa</p>
    <a href="#">Ko'rish →</a>
  </article>
  <article class="karta">
    <img src="/static/img/frontend/mushuk.svg" alt="Blog sahifasi">
    <h3>Blog</h3>
    <p>Uy hayvonlari haqida blog</p>
    <a href="#">Ko'rish →</a>
  </article>
</div>
```

### 5. To'liq shaxsiy sahifa · Qiyin

Barcha qadamlarni birlashtirib, **bitta to'liq sahifa** yasang. Talablar:

* CSS o'zgaruvchilari (kamida 4 ta) va umumiy qoidalar (`box-sizing`, `img`);
* semantik tuzilma: `header` (logotip + menyu, `sticky`), `main` ichida 3 ta `section` (`id` bilan), `footer`;
* menyudagi havolalar shu bo'limlarga olib borsin (`#id`);
* hero — Grid, telefonda ustun, kengda ikki ustun;
* loyihalar — `auto-fit` to'r, hover effekti bilan;
* aloqa formasi — har bir maydonda `<label>`, `name`, kerakli maydonlar `required`;
* kamida bitta media query va bitta `transition`;
* telefon rejimida gorizontal aylanish bo'lmasin.

```html
<header>...</header>
<main>
  <section id="men">...</section>
  <section id="ishlar">...</section>
  <section id="aloqa">...</section>
</main>
<footer>...</footer>
```

```solution html
<style>
  :root {
    --asosiy: #4f46e5;
    --matn: #1f2937;
    --kulrang: #6b7280;
    --fon: #f8fafc;
    --radius: 14px;
  }
  *, *::before, *::after { box-sizing: border-box; }
  body {
    margin: 0;
    font-family: Arial, sans-serif;
    color: var(--matn);
    background-color: var(--fon);
    line-height: 1.6;
  }
  img { max-width: 100%; height: auto; display: block; }
  header {
    position: sticky;
    top: 0;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px;
    padding: 12px 16px;
    background-color: white;
    border-bottom: 1px solid #e5e7eb;
    z-index: 10;
  }
  .logo { font-weight: 800; color: var(--asosiy); text-decoration: none; }
  nav { display: flex; gap: 14px; }
  nav a { color: var(--matn); text-decoration: none; }
  nav a:hover { color: var(--asosiy); }
  section { padding: 28px 16px; }
  h2 { margin-top: 0; }
  .hero {
    display: grid;
    gap: 16px;
    justify-items: center;
    text-align: center;
    background-color: #eef2ff;
  }
  .hero img { width: 120px; height: 120px; border-radius: 50%; }
  .hero h1 { font-size: clamp(1.75rem, 5vw, 2.5rem); margin: 0; line-height: 1.2; }
  .tugma {
    display: inline-block;
    padding: 10px 20px;
    border: 0;
    border-radius: 999px;
    background-color: var(--asosiy);
    color: white;
    text-decoration: none;
    font: inherit;
    cursor: pointer;
    transition: transform 0.2s ease;
  }
  .tugma:hover { transform: translateY(-2px); }
  .kartalar {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
    gap: 12px;
  }
  .karta {
    padding: 14px;
    background-color: white;
    border: 1px solid #e5e7eb;
    border-radius: var(--radius);
    transition: transform 0.25s ease, box-shadow 0.25s ease;
  }
  .karta:hover {
    transform: translateY(-5px);
    box-shadow: 0 10px 20px rgba(0, 0, 0, 0.1);
  }
  .karta p { margin: 0; color: var(--kulrang); }
  form { display: grid; gap: 10px; max-width: 420px; }
  label { display: grid; gap: 4px; font-weight: bold; }
  input, textarea {
    padding: 10px;
    border: 2px solid #e5e7eb;
    border-radius: 10px;
    font: inherit;
  }
  .yubor { justify-self: start; }
  footer {
    padding: 16px;
    text-align: center;
    background-color: var(--matn);
    color: #d1d5db;
  }
  @media (min-width: 560px) {
    .hero {
      grid-template-columns: auto 1fr;
      justify-items: start;
      align-items: center;
      text-align: left;
    }
  }
</style>
<header>
  <a class="logo" href="#men">Sardor.dev</a>
  <nav>
    <a href="#men">Men</a>
    <a href="#ishlar">Ishlar</a>
    <a href="#aloqa">Aloqa</a>
  </nav>
</header>
<main>
  <section id="men" class="hero">
    <img src="/static/img/frontend/avatar.svg" alt="Sardorning surati">
    <div>
      <h1>Salom, men Sardor</h1>
      <p>10-sinf o'quvchisiman. HTML va CSS bilan saytlar yasayman.</p>
      <a class="tugma" href="#aloqa">Bog'lanish</a>
    </div>
  </section>
  <section id="ishlar">
    <h2>Ishlarim</h2>
    <div class="kartalar">
      <article class="karta"><h3>Kafe sahifasi</h3><p>Menyu va narxlar</p></article>
      <article class="karta"><h3>Galereya</h3><p>Grid bilan rasmlar</p></article>
      <article class="karta"><h3>Blog</h3><p>Moslashuvchan maqolalar</p></article>
    </div>
  </section>
  <section id="aloqa">
    <h2>Aloqa</h2>
    <form action="/xabar" method="post">
      <label>Ismingiz <input type="text" name="ism" required></label>
      <label>Email <input type="email" name="email" required></label>
      <label>Xabar <textarea name="xabar" rows="3"></textarea></label>
      <button class="tugma yubor" type="submit">Yuborish</button>
    </form>
  </section>
</main>
<footer>© 2026 Sardor · HTML va CSS bilan yasalgan</footer>
```
