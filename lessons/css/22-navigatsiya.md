---
title: Navigatsiya paneli — vertikal va gorizontal menyu
part: komponentlar
summary: Menyu — havolalar ro'yxati; list-style va padding'ni olib tashlash; vertikal menyu (blok havolalar, faol band, chegaralar, butun balandlikdagi yon panel); gorizontal menyu (inline, float va flex usullari); faol band, o'ngga surilgan band, ajratuvchi chiziq, yopishqoq menyu
minutes: 30
w3s: css_navbar css_navbar_vertical css_navbar_horizontal
---

Navigatsiya paneli (menyu) — saytning bo'limlariga o'tish havolalari. To'g'ri HTML tuzilmasi oddiy: havolalardan iborat ro'yxat, uning atrofida `<nav>` tegi. Qolgan hamma narsani — menyu vertikalmi, gorizontalmi, qanday rangda — CSS hal qiladi.

## Qoidalar

1. Menyu HTML'i: `<nav>` ichida `<ul>`, har `<li>` da bitta `<a>`. Bu ham mantiqiy, ham ekran o'quvchi dasturlarga tushunarli.
2. Avval ro'yxatning standart ko'rinishini tozalang: `list-style: none; margin: 0; padding: 0;`.
3. Vertikal menyuda havolalarga `display: block` bering — butun qator bosiladigan bo'ladi.
4. Gorizontal menyu uchun eng qulay usul — `ul` ga `display: flex`. Eski usullar: `li { display: inline; }` yoki `li { float: left; }`.
5. Joriy sahifa havolasiga `class="faol"` (va `aria-current="page"`) berib, uni boshqa rang bilan ajrating.
6. Havolalarga hover uslubini albatta bering — foydalanuvchi bosish mumkinligini ko'rsin.
7. Menyuni sahifa surilganda ko'rinib turishi uchun `position: sticky; top: 0;` bering.

## Vertikal menyu

```html
<style>
  .vertikal ul { list-style: none; margin: 0; padding: 0; width: 200px; background: #f1f5f9; border: 1px solid #cbd5e1; }
  .vertikal li { border-bottom: 1px solid #cbd5e1; }
  .vertikal li:last-child { border-bottom: none; }
  .vertikal a { display: block; padding: 10px 14px; color: #0f172a; text-decoration: none; font-family: Arial; }
  .vertikal a:hover { background: #cbd5e1; }
  .vertikal a.faol { background: #16a34a; color: white; }
</style>
<nav class="vertikal">
  <ul>
    <li><a class="faol" href="#" aria-current="page">Bosh sahifa</a></li>
    <li><a href="#">Yangiliklar</a></li>
    <li><a href="#">Kurslar</a></li>
    <li><a href="#">Aloqa</a></li>
  </ul>
</nav>
```

* `display: block` — havola butun qatorni egalladi, matnning o'zigagina emas, butun qatorga bosish mumkin;
* `li` lar orasida chiziq, oxirgisida yo'q (`:last-child`);
* faol band yashil fonda — foydalanuvchi qaysi sahifada turganini biladi.

### Butun balandlikdagi yon panel

```html
<style>
  .sahifa { position: relative; height: 220px; border: 1px solid #cbd5e1; font-family: Arial; }
  .yon { position: absolute; top: 0; left: 0; bottom: 0; width: 160px; background: #1e293b; overflow: auto; }
  .yon a { display: block; padding: 12px 16px; color: #cbd5e1; text-decoration: none; }
  .yon a:hover { background: #334155; color: white; }
  .kontent { margin-left: 160px; padding: 12px 16px; }
</style>
<div class="sahifa">
  <nav class="yon">
    <a href="#">Panel</a>
    <a href="#">O'quvchilar</a>
    <a href="#">Baholar</a>
    <a href="#">Sozlamalar</a>
  </nav>
  <div class="kontent">Asosiy kontent yon panel kengligicha (160px) chapdan surilgan.</div>
</div>
```

Haqiqiy saytda yon panelga `position: fixed; height: 100%;` beriladi — u butun oyna balandligida turadi va sahifa surilsa ham joyidan qimirlamaydi. Bu yerda natija oynasi kichik bo'lgani uchun `absolute` ishlatildi.

## Gorizontal menyu

```html
<style>
  .gor ul { list-style: none; margin: 0; padding: 0; display: flex; background: #0f172a; font-family: Arial; }
  .gor a { display: block; padding: 14px 18px; color: white; text-decoration: none; }
  .gor a:hover { background: #334155; }
  .gor a.faol { background: #2563eb; }
  .gor .ong { margin-left: auto; }
</style>
<nav class="gor">
  <ul>
    <li><a class="faol" href="#" aria-current="page">Bosh sahifa</a></li>
    <li><a href="#">Kurslar</a></li>
    <li><a href="#">Aloqa</a></li>
    <li class="ong"><a href="#">Kirish</a></li>
  </ul>
</nav>
```

* `display: flex` — `li` lar bir qatorga tizildi;
* `.ong { margin-left: auto; }` — «Kirish» bandi o'ng chetga surildi (bo'sh joy hammasi uning chap tomoniga berildi);
* havolalar `display: block` va padding bilan katta bosiladigan maydonga ega.

### inline va float usullari

```html
<style>
  .inl ul { list-style: none; padding: 0; margin: 0 0 10px; }
  .inl li { display: inline; }
  .inl a { padding: 6px 10px; color: #0369a1; }
  .inl li + li { border-left: 1px solid #94a3b8; }
  .flt ul { list-style: none; padding: 0; margin: 0; background: #ecfdf5; display: flow-root; }
  .flt li { float: left; }
  .flt a { display: block; padding: 10px 14px; color: #065f46; text-decoration: none; }
  .flt a:hover { background: #a7f3d0; }
</style>
<nav class="inl"><ul><li><a href="#">Uy</a></li><li><a href="#">Blog</a></li><li><a href="#">Aloqa</a></li></ul></nav>
<nav class="flt"><ul><li><a href="#">Uy</a></li><li><a href="#">Blog</a></li><li><a href="#">Aloqa</a></li></ul></nav>
```

* `inline` — oddiy matnli menyu, bandlar orasida vertikal ajratuvchi chiziq (`li + li` ning chap chegarasi);
* `float` — eski saytlarda ko'p uchraydigan usul; ota-elementga `display: flow-root` kerak, aks holda foni ko'rinmaydi.

### Yopishqoq menyu

Ichini pastga suring:

```html
<style>
  .oyna { height: 180px; overflow-y: auto; border: 1px solid #cbd5e1; font-family: Arial; }
  .yopishqoq { position: sticky; top: 0; display: flex; gap: 4px; padding: 8px; margin: 0; list-style: none; background: #7c3aed; }
  .yopishqoq a { color: white; text-decoration: none; padding: 6px 10px; border-radius: 6px; }
  .yopishqoq a:hover { background: rgba(255, 255, 255, 0.2); }
  .oyna p { padding: 0 12px; }
</style>
<div class="oyna">
  <ul class="yopishqoq"><li><a href="#">Uy</a></li><li><a href="#">Darslar</a></li><li><a href="#">Profil</a></li></ul>
  <p>Menyu tepada yopishib qoladi.</p><p>Matn surilmoqda.</p><p>Yana matn.</p><p>Yana matn.</p><p>Yana matn.</p><p>Oxiri.</p>
</div>
```

## Nima qilish kerak

1. Menyuni har doim `<nav>` + `<ul>` + `<a>` tuzilmasida yozing.
2. Gorizontal menyu uchun `display: flex` dan boshlang; o'ngdagi bandga `margin-left: auto`.
3. Joriy sahifa havolasiga `faol` class va `aria-current="page"` bering.
4. Havolalarning bosiladigan maydonini padding bilan kattalashtiring — telefonda barmoq bilan bosish oson bo'lsin.
5. Menyuni **Tab** bilan aylanib chiqing: har bir havola fokusda ko'rinishini tekshiring.

## O'zingizni tekshiring

```quiz
? Menyu uchun eng to'g'ri HTML tuzilmasi?
- Bir nechta `<div>` va `<span>`
+ `<nav>` ichida `<ul>`, har `<li>` da `<a>`
- `<table>` qatorlari
- Faqat `<p>` lar

? Vertikal menyuda butun qator bosiladigan bo'lishi uchun havolaga nima beriladi?
- `display: inline;`
+ `display: block;`
- `float: left;`
- `list-style: none;`

? Gorizontal flex menyuda bitta bandni o'ng chetga surish uchun?
- `float: right;`
- `text-align: right;`
+ `margin-left: auto;`
- `position: right;`

? Ro'yxat markerlari va standart chekinishni olib tashlash uchun?
+ `list-style: none; margin: 0; padding: 0;`
- `display: none;`
- `text-decoration: none;`
- `border: none;`

? Sahifa surilganda ham menyu tepada ko'rinib turishi uchun?
- `position: relative;`
+ `position: sticky; top: 0;`
- `display: flex;`
- `z-index: 1;`
```

## Topshiriqlar

### 1. Oddiy vertikal menyu · Oson

4 bandli vertikal menyu yozing: kengligi 180px, havolalar blok, padding 8px 12px, hover'da fon `#e0f2fe`, markersiz.

```solution html
<style>
  nav ul { list-style: none; margin: 0; padding: 0; width: 180px; }
  nav a { display: block; padding: 8px 12px; color: #0f172a; text-decoration: none; }
  nav a:hover { background: #e0f2fe; }
</style>
<nav>
  <ul>
    <li><a href="#">Profil</a></li>
    <li><a href="#">Darslar</a></li>
    <li><a href="#">Baholar</a></li>
    <li><a href="#">Chiqish</a></li>
  </ul>
</nav>
```

### 2. Gorizontal menyu · Oson

`display: flex` bilan 4 bandli gorizontal menyu yozing: fon to'q yashil (`#065f46`), havolalar oq, padding 12px 16px, hover'da fon ochroq.

```solution html
<style>
  nav ul { list-style: none; margin: 0; padding: 0; display: flex; background: #065f46; }
  nav a { display: block; padding: 12px 16px; color: white; text-decoration: none; }
  nav a:hover { background: #047857; }
</style>
<nav>
  <ul>
    <li><a href="#">Bosh sahifa</a></li>
    <li><a href="#">Maqolalar</a></li>
    <li><a href="#">Galereya</a></li>
    <li><a href="#">Aloqa</a></li>
  </ul>
</nav>
```

### 3. Faol band va o'ngdagi tugma · O'rtacha

Gorizontal menyuda: birinchi band faol (oq fon, to'q matn, pastda 3px ko'k chiziq), oxirgi band — «Ro'yxatdan o'tish» o'ng chetda, ko'k fonli tugma ko'rinishida. Menyu foni `#f8fafc`, pastida 1px chiziq.

```solution html
<style>
  nav ul { list-style: none; margin: 0; padding: 0 8px; display: flex; align-items: center; background: #f8fafc; border-bottom: 1px solid #e2e8f0; font-family: Arial; }
  nav a { display: block; padding: 12px 14px; color: #475569; text-decoration: none; border-bottom: 3px solid transparent; }
  nav a:hover { color: #0f172a; }
  nav a.faol { background: white; color: #0f172a; border-bottom-color: #2563eb; }
  nav .ong { margin-left: auto; }
  nav .ong a { background: #2563eb; color: white; border-radius: 6px; padding: 8px 14px; border-bottom: none; }
</style>
<nav>
  <ul>
    <li><a class="faol" href="#" aria-current="page">Bosh sahifa</a></li>
    <li><a href="#">Kurslar</a></li>
    <li><a href="#">Narxlar</a></li>
    <li class="ong"><a href="#">Ro'yxatdan o'tish</a></li>
  </ul>
</nav>
```

### 4. Ikonkali yon menyu · O'rtacha

Kengligi 200px, to'q fonli yon menyu yozing. Har havolada emoji-ikonka (`span`) va matn, orasida 10px. Faol band chap tomonida 4px sariq chiziq va ochroq fon bilan ajralsin.

```solution html
<style>
  .yon { width: 200px; background: #1e293b; padding: 8px 0; font-family: Arial; }
  .yon a { display: flex; gap: 10px; padding: 10px 16px; color: #cbd5e1; text-decoration: none; border-left: 4px solid transparent; }
  .yon a:hover { background: #334155; }
  .yon a.faol { background: #334155; color: white; border-left-color: #facc15; }
</style>
<nav class="yon">
  <a class="faol" href="#" aria-current="page"><span aria-hidden="true">🏠</span>Bosh sahifa</a>
  <a href="#"><span aria-hidden="true">📚</span>Darslar</a>
  <a href="#"><span aria-hidden="true">📊</span>Statistika</a>
  <a href="#"><span aria-hidden="true">⚙️</span>Sozlamalar</a>
</nav>
```

### 5. Sayt sarlavhasi · Qiyin

Sayt sarlavhasini yasang: chapda logotip matni (qalin, 20px), o'rtada menyu (3 havola, orasida 4px), o'ngda «Kirish» tugmasi. Hammasi bir qatorda vertikal markazda (`display: flex; align-items: center;`), sarlavha balandligi 60px, oq fon, pastida soya (`box-shadow: 0 1px 4px rgba(0,0,0,0.1)`). Sarlavha aylantiriladigan oyna ichida `sticky` bo'lsin.

```solution html
<style>
  .oyna { height: 220px; overflow-y: auto; background: #f1f5f9; font-family: Arial; }
  header { position: sticky; top: 0; height: 60px; display: flex; align-items: center; gap: 24px; padding: 0 16px;
           background: white; box-shadow: 0 1px 4px rgba(0, 0, 0, 0.1); }
  .logo { font-size: 20px; font-weight: bold; color: #2563eb; }
  header ul { list-style: none; margin: 0; padding: 0; display: flex; gap: 4px; }
  header ul a { padding: 8px 12px; color: #334155; text-decoration: none; border-radius: 6px; }
  header ul a:hover { background: #f1f5f9; }
  .kirish { margin-left: auto; padding: 8px 16px; background: #0f172a; color: white; text-decoration: none; border-radius: 6px; }
  .oyna p { padding: 0 16px; }
</style>
<div class="oyna">
  <header>
    <span class="logo">Bilimdon</span>
    <nav><ul><li><a href="#">Darslar</a></li><li><a href="#">Testlar</a></li><li><a href="#">Reyting</a></li></ul></nav>
    <a class="kirish" href="#">Kirish</a>
  </header>
  <p>Sahifa matni.</p><p>Pastga suring.</p><p>Sarlavha tepada qoladi.</p><p>Yana matn.</p><p>Oxiri.</p>
</div>
```
