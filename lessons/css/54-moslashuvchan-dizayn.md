---
title: Moslashuvchan veb-dizayn — viewport, to'r va media query
part: responsive
summary: Moslashuvchan dizayn (RWD) nima; viewport meta tegi va nima uchun kerak; moslashuvchan to'r — foiz, fr va max-width; matn o'lchami va qatorlar uzunligi; media query bilan to'xtash nuqtalari; mobile-first; gorizontal aylantirishdan qochish; telefon, planshet va kompyuterda tekshirish
minutes: 30
w3s: css_rwd_intro css_rwd_viewport css_rwd_grid css_rwd_mediaqueries
---

Moslashuvchan veb-dizayn (Responsive Web Design) — bitta sahifa har qanday ekranda: telefon, planshet, noutbuk yoki katta monitorda qulay ko'rinishi. Buning uchun alohida «mobil sayt» yasash shart emas: HTML bitta, CSS esa ekran kengligiga qarab maketni o'zgartiradi. Bu darsda oldingi darslarda o'rganilganlarni — foizlar, flexbox, grid, media query — bitta yaxlit yondashuvga birlashtiramiz.

## Qoidalar

1. Har bir sahifa `<head>` ida viewport meta tegi bo'lishi shart: `<meta name="viewport" content="width=device-width, initial-scale=1">`. Busiz telefon sahifani 980px li kompyuter ekrani deb hisoblab, kichraytirib ko'rsatadi va media query'lar ishlamaydi.
2. Qat'iy kengliklar (`width: 960px`) o'rniga moslashuvchan o'lchamlar: `%`, `fr`, `max-width`, `min()`, `clamp()`.
3. Kontent konteyneri: `width: min(100% - 2rem, 1100px); margin: 0 auto;` — telefonda chetlarda 1rem joy, katta ekranda 1100px dan oshmaydi.
4. Sahifada **gorizontal aylantirish** (yon tomonga surish) bo'lmasligi kerak: rasmlar `max-width: 100%`, uzun so'zlar `overflow-wrap: break-word`, jadvallar `overflow-x: auto` li o'rovchi ichida.
5. Matn qatori juda uzun bo'lmasin — taxminan 60–75 belgi: `max-width: 65ch`. Shrift o'lchami `rem` va `clamp()` bilan.
6. Mobile-first: avval telefon uchun bitta ustunli oddiy uslub, keyin `@media (min-width: ...)` bilan kattaroq ekranlar uchun ustunlar.
7. Tugma va havolalar telefonda barmoq bilan bosiladigan bo'lsin (kamida ~44px balandlik), hover'ga bog'liq muhim funksiya bo'lmasin.

## Viewport

```html
<!DOCTYPE html>
<html lang="uz">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Moslashuvchan sahifa</title>
</head>
<body>
  <p>width=device-width — sahifa kengligi qurilma ekrani kengligiga teng.</p>
  <p>initial-scale=1 — sahifa ochilganda kattalashtirilmagan (1:1).</p>
</body>
</html>
```

* `width=device-width` — brauzer sahifa kengligini telefon ekrani kengligiga (masalan, 390px) tenglashtiradi;
* `initial-scale=1` — boshlang'ich masshtab 100%;
* `user-scalable=no` yoki `maximum-scale=1` yozmang — ko'zi zaif foydalanuvchilar sahifani kattalashtira olmay qoladi.

Bu darsdagi natija oynalarida viewport allaqachon to'g'ri sozlangan; o'z saytingizda uni har sahifaga qo'shishni unutmang.

## Moslashuvchan to'r

```html
<style>
  * { box-sizing: border-box; }
  .konteyner { width: min(100% - 2rem, 900px); margin: 0 auto; font-family: Arial; }
  .qator { display: flex; flex-wrap: wrap; gap: 12px; margin-bottom: 12px; }
  .ustun { flex: 1 1 200px; padding: 14px; border-radius: 8px; background: #e0f2fe; }
  .tor { display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 12px; }
  .tor div { padding: 20px; background: #ede9fe; border-radius: 8px; text-align: center; }
</style>
<div class="konteyner">
  <div class="qator">
    <div class="ustun">Flex: kamida 200px</div>
    <div class="ustun">Flex: kamida 200px</div>
    <div class="ustun">Flex: kamida 200px</div>
  </div>
  <div class="tor"><div>Grid</div><div>auto-fit</div><div>minmax</div><div>160px</div></div>
</div>
```

Media query'siz ikki usul:

* **flex**: `flex: 1 1 200px` + `flex-wrap: wrap` — sig'masa, keyingi qatorga o'tadi (50-dars);
* **grid**: `repeat(auto-fit, minmax(160px, 1fr))` — ustunlar soni o'zi o'zgaradi (51-dars);
* `.konteyner` — `min(100% - 2rem, 900px)`: telefonda deyarli to'liq kenglik, katta ekranda markazda 900px.

Natija oynasini toraytiring: hech narsa yon tomonga chiqib ketmaydi.

## Media query bilan maket

```html
<style>
  * { box-sizing: border-box; }
  body { margin: 0; font: 16px/1.6 Arial; }
  .sarlavha { display: flex; flex-direction: column; align-items: center; gap: 8px; padding: 12px; background: #0f172a; color: white; }
  .sarlavha nav { display: flex; flex-wrap: wrap; justify-content: center; gap: 4px; }
  .sarlavha a { padding: 10px 12px; color: #e2e8f0; text-decoration: none; border-radius: 6px; }
  .sarlavha a:hover { background: #334155; }
  .maket { display: grid; gap: 16px; width: min(100% - 2rem, 1000px); margin: 16px auto; }
  .maket article { max-width: 65ch; }
  .maket h1 { font-size: clamp(1.5rem, 5vw, 2.4rem); line-height: 1.2; margin: 0 0 8px; }
  .maket aside { padding: 14px; background: #f1f5f9; border-radius: 8px; }
  @media (min-width: 700px) {
    .sarlavha { flex-direction: row; justify-content: space-between; }
    .maket { grid-template-columns: 1fr 260px; }
  }
</style>
<header class="sarlavha">
  <strong>Bilimdon</strong>
  <nav><a href="#">Darslar</a><a href="#">Testlar</a><a href="#">Natijalar</a></nav>
</header>
<div class="maket">
  <article>
    <h1>Moslashuvchan dizayn asoslari</h1>
    <p>Bu matn qatori 65 belgidan uzun bo'lmaydi — katta ekranda ham o'qish qulay. Sarlavha shrifti oynaga qarab o'zgaradi, lekin 1.5rem dan kichik va 2.4rem dan katta bo'lmaydi.</p>
  </article>
  <aside>Telefonda bu panel matn ostida, 700px dan keng ekranda esa o'ngda turadi.</aside>
</div>
```

1. Telefon uchun: sarlavha va menyu ustma-ust, markazda; maket bitta ustun;
2. `min-width: 700px` dan: sarlavha bir qatorda (`space-between`), maket ikki ustun — `1fr 260px`;
3. hamma ekranda: matn qatori `65ch` bilan cheklangan, sarlavha `clamp()` bilan o'lchanadi, menyu havolalari katta padding bilan bosishga qulay.

## Tekshirish

Brauzerda **F12** bosing, keyin qurilma rejimini yoqing (**Ctrl + Shift + M**). Yuqoridagi ro'yxatdan telefon modelini tanlang yoki kenglikni qo'lda torting.

| Kenglik | Nimani tekshirish kerak |
|---|---|
| 320–400px (telefon) | gorizontal aylantirish yo'qmi, matn o'qiladimi, tugmalar bosishga qulaymi |
| 600–800px (planshet) | ustunlar to'g'ri o'tadimi, bo'sh joy ko'p emasmi |
| 1200px+ (kompyuter) | kontent haddan tashqari cho'zilmaganmi, qatorlar juda uzun emasmi |

## Nima qilish kerak

1. Saytingizning har bir sahifasida viewport meta tegi borligini tekshiring.
2. Qat'iy `width` qiymatlarini qidirib, ularni `max-width`, `%`, `fr` yoki `min()` bilan almashtiring.
3. Maketni avval telefon uchun yozing, keyin `min-width` media query'lar bilan kengaytiring.
4. Sahifani 320px kenglikda ochib, gorizontal aylantirish yo'qligiga ishonch hosil qiling.
5. Matnli bloklarga `max-width: 65ch` bering.

## O'zingizni tekshiring

```quiz
? Viewport meta tegi bo'lmasa telefonda nima bo'ladi?
+ Sahifa kompyuter kengligida chizilib, kichraytirib ko'rsatiladi; media query'lar to'g'ri ishlamaydi
- Sahifa ochilmaydi
- Sahifa avtomatik moslashadi
- Faqat rasmlar ko'rinmaydi

? Qaysi viewport yozuvi to'g'ri?
- `<meta name="viewport" content="width=980">`
+ `<meta name="viewport" content="width=device-width, initial-scale=1">`
- `<meta viewport="mobile">`
- `<meta name="responsive" content="yes">`

? Nega `user-scalable=no` yozish tavsiya etilmaydi?
- Sahifa sekinlashadi
+ Foydalanuvchilar sahifani kattalashtira olmaydi — bu qulaylikka zid
- Media query'lar ishlamaydi
- Rasmlar buziladi

? Matn qatori o'qish uchun qulay uzunlikda bo'lishi uchun?
- `width: 100vw;`
+ `max-width: 65ch;`
- `font-size: 2vw;`
- `white-space: nowrap;`

? Media query'siz moslashuvchan kartalar to'ri uchun?
- `grid-template-columns: repeat(4, 250px);`
+ `grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));`
- `float: left; width: 25%;`
- `display: table;`
```

## Topshiriqlar

### 1. Moslashuvchan konteyner · Oson

Kontent konteyneri yasang: kengligi `min(100% - 2rem, 800px)`, markazda, ichida sarlavha va paragraf, paragraf `max-width: 65ch`.

```solution html
<style>
  .konteyner { width: min(100% - 2rem, 800px); margin: 0 auto; font: 16px/1.6 Arial; }
  .konteyner p { max-width: 65ch; }
</style>
<div class="konteyner">
  <h1>Maqola</h1>
  <p>Bu paragrafning qatorlari 65 belgidan uzun bo'lmaydi, konteyner esa katta ekranda 800px dan oshmaydi va telefonda chetlarda joy qoldiradi.</p>
</div>
```

### 2. Gorizontal aylantirishsiz · Oson

Quyidagi uchta muammoni tuzating: 900px li rasm (`max-width: 100%; height: auto`), uzun havola matni (`overflow-wrap: break-word`), keng jadval (`overflow-x: auto` li o'rovchi). Sahifa 320px da ham yon tomonga surilmasin.

```solution html
<style>
  body { font-family: Arial; }
  img { max-width: 100%; height: auto; }
  p { overflow-wrap: break-word; }
  .jadval-orovchi { overflow-x: auto; }
  table { border-collapse: collapse; min-width: 600px; }
  td { border: 1px solid #cbd5e1; padding: 6px; }
</style>
<img src="/static/img/frontend/manzara.svg" alt="Manzara" width="900">
<p>Manzil: https://maktab.example.uz/darslar/css/moslashuvchan-dizayn/topshiriqlar/ikkinchi</p>
<div class="jadval-orovchi">
  <table><tr><td>Ism</td><td>Familiya</td><td>Sinf</td><td>Matematika</td><td>Fizika</td><td>Ona tili</td></tr></table>
</div>
```

### 3. Mobile-first ikki ustun · O'rtacha

Maket yasang: telefonda asosiy qism va yon panel ustma-ust (grid, bitta ustun), 720px dan `grid-template-columns: 2fr 1fr`. Sarlavha shrifti `clamp(1.4rem, 4vw, 2.2rem)`.

```solution html
<style>
  * { box-sizing: border-box; }
  .maket { display: grid; gap: 16px; width: min(100% - 2rem, 1000px); margin: 0 auto; font-family: Arial; }
  h1 { font-size: clamp(1.4rem, 4vw, 2.2rem); }
  aside { padding: 12px; background: #f1f5f9; border-radius: 8px; }
  @media (min-width: 720px) { .maket { grid-template-columns: 2fr 1fr; } }
</style>
<div class="maket">
  <main><h1>Asosiy maqola</h1><p>Maqola matni.</p></main>
  <aside>Yon panel</aside>
</div>
```

### 4. Moslashuvchan menyu · O'rtacha

Sarlavha paneli: telefonda logotip markazda, ostida havolalar (flex, `flex-wrap: wrap`, markazda, har havola kamida 44px balandlikda). 640px dan logotip chapda, havolalar o'ngda (`justify-content: space-between`).

```solution html
<style>
  header { display: flex; flex-direction: column; align-items: center; gap: 6px; padding: 10px; background: #134e4a; font-family: Arial; }
  .logo { color: white; font-weight: bold; font-size: 20px; }
  nav { display: flex; flex-wrap: wrap; justify-content: center; gap: 4px; }
  nav a { display: flex; align-items: center; min-height: 44px; padding: 0 12px; color: #ccfbf1; text-decoration: none; border-radius: 6px; }
  nav a:hover { background: #0f766e; }
  @media (min-width: 640px) { header { flex-direction: row; justify-content: space-between; } }
</style>
<header>
  <span class="logo">Bilimdon</span>
  <nav><a href="#">Bosh sahifa</a><a href="#">Darslar</a><a href="#">Testlar</a><a href="#">Aloqa</a></nav>
</header>
```

### 5. To'liq moslashuvchan bosh sahifa · Qiyin

Bosh sahifa yasang (mobile-first): sarlavha paneli (4-topshiriqdagi kabi), katta banner (`manzara.svg` fon, `cover`, balandligi `clamp(180px, 40vw, 360px)`, ustida `clamp()` o'lchamli sarlavha), kurslar kartalari (`repeat(auto-fit, minmax(200px, 1fr))`), ikki ustunli «Biz haqimizda» bo'limi (telefonda bitta ustun, 760px dan `1fr 1fr`, rasm `max-width: 100%`) va pastki qism. Hech qayerda gorizontal aylantirish bo'lmasin.

```solution html
<style>
  * { box-sizing: border-box; }
  body { margin: 0; font: 16px/1.6 Arial; color: #0f172a; }
  img { max-width: 100%; height: auto; display: block; }
  header { display: flex; flex-direction: column; align-items: center; gap: 6px; padding: 10px; background: #0f172a; }
  header strong { color: white; font-size: 20px; }
  header nav { display: flex; flex-wrap: wrap; justify-content: center; gap: 4px; }
  header a { display: flex; align-items: center; min-height: 44px; padding: 0 12px; color: #e2e8f0; text-decoration: none; }
  .banner { display: flex; align-items: center; justify-content: center; height: clamp(180px, 40vw, 360px); padding: 1rem; text-align: center;
            background: linear-gradient(rgba(0, 0, 0, 0.45), rgba(0, 0, 0, 0.45)), url("/static/img/frontend/manzara.svg") center / cover; color: white; }
  .banner h1 { margin: 0; font-size: clamp(1.6rem, 6vw, 3.2rem); line-height: 1.2; }
  .konteyner { width: min(100% - 2rem, 1100px); margin: 24px auto; }
  .kartalar { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 16px; }
  .karta { padding: 16px; border: 1px solid #e2e8f0; border-radius: 10px; }
  .haqida { display: grid; gap: 20px; align-items: center; }
  .haqida p { max-width: 65ch; }
  footer { padding: 16px; text-align: center; background: #f1f5f9; }
  @media (min-width: 640px) { header { flex-direction: row; justify-content: space-between; } }
  @media (min-width: 760px) { .haqida { grid-template-columns: 1fr 1fr; } }
</style>
<header>
  <strong>Bilimdon</strong>
  <nav><a href="#">Kurslar</a><a href="#">Testlar</a><a href="#">Aloqa</a></nav>
</header>
<section class="banner"><h1>Bilimingizni sinab ko'ring</h1></section>
<div class="konteyner">
  <h2>Kurslar</h2>
  <div class="kartalar">
    <div class="karta"><h3>HTML</h3><p>Sahifa tuzilishi</p></div>
    <div class="karta"><h3>CSS</h3><p>Sahifa ko'rinishi</p></div>
    <div class="karta"><h3>Python</h3><p>Dasturlash</p></div>
  </div>
</div>
<div class="konteyner haqida">
  <img src="/static/img/frontend/manzara.svg" alt="Maktab sayohati">
  <div><h2>Biz haqimizda</h2><p>Bilimdon — maktab o'quvchilari uchun test va darslar platformasi. Sahifa telefon, planshet va kompyuterda bir xil qulay ochiladi.</p></div>
</div>
<footer>© 2026 Bilimdon</footer>
```
