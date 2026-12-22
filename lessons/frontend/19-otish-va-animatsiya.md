---
title: O'tishlar va animatsiya
part: css-zamonaviy
summary: hover va focus holatlari, transition, transform — siljitish, kattalashtirish, burish; @keyframes va animation; harakatni kamaytirish sozlamasi
minutes: 30
---

Sichqoncha ustiga borganda tugma ohista rangini o'zgartirsa, kartochka biroz ko'tarilsa, yuklanish belgisi aylansa — sahifa «tirik» bo'lib qoladi. Bularning hammasi JavaScript'siz, faqat CSS bilan qilinadi. Bu darsda uchta vositani o'rganamiz: **transition** (silliq o'tish), **transform** (shaklni o'zgartirish) va **animation** (takrorlanadigan harakat).

## Qoidalar

1. `transition` elementning **o'zida** yoziladi (`:hover` ichida emas) — shunda o'tish ikki tomonga ham silliq bo'ladi.
2. `transition` da xususiyat, davomiylik va tezlik egri chizig'i yoziladi: `transition: background-color 0.3s ease;`.
3. Faqat **sonli** qiymatlar silliq o'tadi: rang, o'lcham, `opacity`, `transform`. `display: none` dan `block` ga silliq o'tib bo'lmaydi.
4. Harakat uchun `top/left/width` emas, `transform` va `opacity` ishlating — ular tezroq ishlaydi va sahifani «silkitmaydi».
5. Bir nechta transform bitta qatorda, probel bilan yoziladi: `transform: translateY(-4px) scale(1.05);`.
6. `@keyframes` animatsiya bosqichlarini nomlab e'lon qiladi, `animation` esa uni elementga ulaydi.
7. Animatsiyalar qisqa bo'lsin: interfeysda 150–400 millisekund. Uzoq va keraksiz harakat bezovta qiladi.
8. Ba'zi odamlarda harakat bosh aylanishini keltirib chiqaradi: `@media (prefers-reduced-motion: reduce)` ichida animatsiyalarni o'chiring.

## Holatlar: :hover, :focus, :active

Animatsiya odatda holat o'zgarganda boshlanadi:

```html
<style>
  button { padding: 10px 18px; margin: 4px; border: 2px solid #4f46e5; border-radius: 8px; background-color: white; color: #4f46e5; font-size: 16px; cursor: pointer; }
  button:hover { background-color: #eef2ff; }
  button:focus-visible { outline: 3px solid #f59e0b; outline-offset: 2px; }
  button:active { background-color: #4f46e5; color: white; }
  input { padding: 8px; border: 2px solid #cbd5e1; border-radius: 6px; }
  input:focus { border-color: #4f46e5; outline: none; }
</style>
<button>Ustimga boring</button>
<button>Tab bilan tanlang</button>
<input type="text" placeholder="Bosing va yozing" aria-label="Matn">
```

* `:hover` — sichqoncha ustida;
* `:focus` — element tanlangan (bosilgan yoki **Tab** bilan kelingan);
* `:focus-visible` — faqat klaviatura bilan tanlanganda;
* `:active` — bosib turilgan payt.

!!! warning "Ramkani olib tashlamang"
    `outline: none` yozsangiz, klaviatura bilan ishlaydiganlar qaysi element tanlanganini ko'rmay qoladi. Olib tashlasangiz, o'rniga boshqa aniq belgi (chegara rangi, soya) bering.

## transition: silliq o'tish

```html
<style>
  .t { display: inline-block; padding: 12px 20px; margin: 6px; border-radius: 8px; background-color: #0ea5e9; color: white; font-family: Arial, sans-serif; }
  .t:hover { background-color: #f43f5e; }
  .silliq { transition: background-color 0.4s ease; }
  .sekin { transition: background-color 1.5s ease-in-out; }
</style>
<div class="t">transition yo'q</div>
<div class="t silliq">0.4s silliq</div>
<div class="t sekin">1.5s sekin</div>
```

`transition` ning to'liq shakli:

```css
transition: background-color 0.3s ease 0s;
/*          xususiyat        vaqt  egri  kechikish */

transition: transform 0.2s, opacity 0.3s; /* bir nechtasi vergul bilan */
transition: all 0.3s;                     /* hammasi (ehtiyot bo'ling) */
```

Tezlik egri chiziqlari: `ease` (standart, sekin boshlanib, sekin tugaydi), `linear` (bir xil tezlik), `ease-in` (sekin boshlanadi), `ease-out` (sekin tugaydi), `ease-in-out`.

## transform: siljitish, kattalashtirish, burish

| Funksiya | Nima qiladi | Misol |
|---|---|---|
| `translate(x, y)` | Siljitadi | `translateY(-6px)` — 6px yuqoriga |
| `scale(n)` | Kattalashtiradi | `scale(1.1)` — 10% kattaroq |
| `rotate(burchak)` | Buradi | `rotate(15deg)` |
| `skew(burchak)` | Qiyshaytiradi | `skewX(10deg)` |

Quyidagi kartochkalarning ustiga sichqonchani olib boring:

```html
<style>
  .qator { display: flex; gap: 14px; flex-wrap: wrap; padding: 14px; font-family: Arial, sans-serif; }
  .k { width: 90px; height: 90px; display: flex; align-items: center; justify-content: center; border-radius: 12px; background-color: #a78bfa; color: white; transition: transform 0.3s ease; }
  .kotar:hover { transform: translateY(-10px); }
  .katta:hover { transform: scale(1.15); }
  .bur:hover { transform: rotate(20deg); }
  .hammasi:hover { transform: translateY(-6px) scale(1.1) rotate(-6deg); }
</style>
<div class="qator">
  <div class="k kotar">translate</div>
  <div class="k katta">scale</div>
  <div class="k bur">rotate</div>
  <div class="k hammasi">hammasi</div>
</div>
```

Eng ko'p uchraydigan holat — «ko'tariladigan» kartochka: siljish va soya birga o'zgaradi.

```html
<style>
  .karta { width: 220px; padding: 18px; margin: 14px; border-radius: 14px; background-color: white; border: 1px solid #e5e7eb; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.08); transition: transform 0.25s ease, box-shadow 0.25s ease; font-family: Arial, sans-serif; }
  .karta:hover { transform: translateY(-6px); box-shadow: 0 14px 24px rgba(0, 0, 0, 0.15); }
</style>
<div class="karta">
  <h3>Grid kursi</h3>
  <p>Ustimga sichqonchani olib boring.</p>
</div>
```

## @keyframes va animation

`transition` faqat holat o'zgarganda, bir marta ishlaydi. O'zi boshlanadigan yoki takrorlanadigan harakat uchun **animatsiya** kerak:

```html
<style>
  @keyframes aylanish {
    from { transform: rotate(0deg); }
    to { transform: rotate(360deg); }
  }
  @keyframes urish {
    0%, 100% { transform: scale(1); }
    50% { transform: scale(1.25); }
  }
  @keyframes paydo {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
  }
  .yuklash { width: 40px; height: 40px; border: 5px solid #e5e7eb; border-top-color: #2563eb; border-radius: 50%; animation: aylanish 1s linear infinite; }
  .yurak { display: inline-block; font-size: 40px; animation: urish 0.8s ease-in-out infinite; }
  .xabar { padding: 12px; background-color: #dcfce7; border-radius: 8px; font-family: Arial, sans-serif; animation: paydo 0.6s ease-out; }
</style>
<div class="yuklash"></div>
<p class="yurak">❤️</p>
<div class="xabar">Men pastdan chiqib keldim. Qayta ko'rish uchun kodda 0.6s ni 1s qiling</div>
```

`animation` qisqa yozuvi:

```css
animation: aylanish 1s linear infinite;
/*         nomi     vaqt egri  necha marta */
```

Boshqa foydali qiymatlar: `animation-delay` (kechikish), `animation-direction: alternate` (borib-qaytish), `animation-fill-mode: forwards` (oxirgi holatda qolish), `animation-iteration-count: 3` (3 marta).

## Harakatni kamaytirish

Operatsion tizimda «Harakatni kamaytirish» sozlamasini yoqqan foydalanuvchilar uchun animatsiyani o'chiring:

```css
@media (prefers-reduced-motion: reduce) {
  * {
    animation: none !important;
    transition: none !important;
  }
}
```

## Nima qilish kerak

1. Sahifangizdagi tugmalar va havolalarga `:hover` va `:focus-visible` holatlarini yozing.
2. Ularga `transition: background-color 0.2s, color 0.2s;` qo'shing — o'tish silliq bo'lsin.
3. Kartochkalarga «ko'tarilish» effektini bering: `transform: translateY(...)` va kuchliroq `box-shadow`.
4. `@keyframes` bilan sahifa ochilganda sarlavhaning ohista paydo bo'lishini yasang.
5. CSS oxiriga `prefers-reduced-motion` qoidasini qo'shing.
6. Animatsiyalar 0.4 sekunddan uzun emasligini tekshiring (yuklanish belgilari bundan mustasno).

## O'zingizni tekshiring

```quiz
? `transition` qayerda yozilgani ma'qul?
+ Elementning o'zida — shunda o'tish ikki tomonga ham silliq bo'ladi
- Faqat `:hover` ichida
- `@keyframes` ichida
- `<head>` da

? Qaysi xususiyat silliq o'tmaydi?
- `opacity`
- `background-color`
+ `display`
- `transform`

? Elementni 10px yuqoriga siljitish uchun nima yoziladi?
- `transform: translateY(10px);`
+ `transform: translateY(-10px);`
- `transform: scale(10px);`
- `transform: rotate(10px);`
> Y o'qi pastga qarab o'sadi, shuning uchun yuqoriga — manfiy qiymat.

? Cheksiz aylanadigan animatsiya qaysi?
- `animation: aylanish 1s;`
+ `animation: aylanish 1s linear infinite;`
- `transition: aylanish infinite;`
- `transform: aylanish 1s;`

? `@keyframes` nima uchun kerak?
- Tugmaga klaviatura tugmasini bog'lash uchun
+ Animatsiya bosqichlarini nom bilan e'lon qilish uchun
- Shriftlarni yuklash uchun
- Media query yozish uchun

? Harakatdan bezovta bo'ladigan foydalanuvchilar uchun qaysi media query ishlatiladi?
- `@media (max-width: 600px)`
- `@media print`
+ `@media (prefers-reduced-motion: reduce)`
- `@media (orientation: landscape)`
```

## Topshiriqlar

### 1. Silliq tugma · Oson

Tugma ustiga sichqoncha borganda fon rangi 0.3 sekund davomida silliq o'zgarsin, kursor «qo'l» ko'rinishida bo'lsin.

```html
<button class="tugma">Yuborish</button>
```

```solution html
<style>
  .tugma {
    padding: 10px 20px;
    border: 0;
    border-radius: 8px;
    background-color: #16a34a;
    color: white;
    font-size: 16px;
    cursor: pointer;
    transition: background-color 0.3s ease;
  }
  .tugma:hover { background-color: #15803d; }
</style>
<button class="tugma">Yuborish</button>
```

### 2. Kattalashadigan rasm · Oson

Rasm ustiga borganda u 10% kattalashsin (`scale`), o'tish 0.3 sekund. Rasm qutidan chiqib ketmasligi uchun o'rab turgan blokka `overflow: hidden` bering.

```html
<div class="ramka">
  <img src="/static/img/frontend/manzara.svg" alt="Manzara">
</div>
```

```solution html
<style>
  .ramka {
    width: 280px;
    overflow: hidden;
    border-radius: 12px;
  }
  .ramka img {
    display: block;
    width: 100%;
    transition: transform 0.3s ease;
  }
  .ramka img:hover { transform: scale(1.1); }
</style>
<div class="ramka">
  <img src="/static/img/frontend/manzara.svg" alt="Manzara">
</div>
```

### 3. Ko'tariladigan kartochka · O'rtacha

Kartochka ustiga borganda 8px yuqoriga ko'tarilsin va soyasi kattalashsin; ikkala o'zgarish ham 0.25 sekundda silliq bo'lsin. Klaviatura bilan kelganda ham (`:focus-visible`) xuddi shunday bo'lsin — kartochka havola (`<a>`) ekaniga e'tibor bering.

```html
<a class="karta" href="#">
  <h3>Flexbox</h3>
  <p>Elementlarni bir qatorga terishni o'rganing.</p>
</a>
```

```solution html
<style>
  .karta {
    display: block;
    width: 240px;
    padding: 18px;
    border-radius: 14px;
    border: 1px solid #e5e7eb;
    color: inherit;
    text-decoration: none;
    font-family: Arial, sans-serif;
    box-shadow: 0 2px 6px rgba(0, 0, 0, 0.08);
    transition: transform 0.25s ease, box-shadow 0.25s ease;
  }
  .karta:hover,
  .karta:focus-visible {
    transform: translateY(-8px);
    box-shadow: 0 14px 24px rgba(0, 0, 0, 0.15);
  }
</style>
<a class="karta" href="#">
  <h3>Flexbox</h3>
  <p>Elementlarni bir qatorga terishni o'rganing.</p>
</a>
```

### 4. Yuklanish belgisi · O'rtacha

`@keyframes` bilan cheksiz aylanadigan yuklanish belgisini yasang: 48×48px doira, kulrang chegara, yuqori chegarasi rangli; bir aylanish 0.8 sekund, tezligi bir xil (`linear`). Ostida «Yuklanmoqda...» yozuvi.

```html
<div class="yuklash"></div>
<p>Yuklanmoqda...</p>
```

```solution html
<style>
  @keyframes aylan {
    from { transform: rotate(0deg); }
    to { transform: rotate(360deg); }
  }
  .yuklash {
    width: 48px;
    height: 48px;
    border: 6px solid #e5e7eb;
    border-top-color: #f97316;
    border-radius: 50%;
    box-sizing: border-box;
    animation: aylan 0.8s linear infinite;
  }
</style>
<div class="yuklash"></div>
<p>Yuklanmoqda...</p>
```

### 5. Jonli banner · Qiyin

Reklama bannerini jonlantiring:

* sahifa ochilganda sarlavha pastdan yuqoriga ko'tarilib, shaffoflikdan paydo bo'lsin (`@keyframes`, 0.6s);
* matn undan 0.2 sekund keyin xuddi shunday paydo bo'lsin (`animation-delay`; kechikish paytida ko'rinmay turishi uchun `animation-fill-mode: both`);
* «Ro'yxatdan o'tish» tugmasi cheksiz, ohista «nafas olsin» (1 dan 1.06 gacha kattalashib-kichrayadi, 1.6s);
* tugma ustiga borganda nafas olish to'xtasin (`animation-play-state: paused`) va rangi silliq o'zgarsin;
* harakatni kamaytirishni yoqqan foydalanuvchilar uchun barcha animatsiyalar o'chirilsin.

```html
<section class="banner">
  <h2>Yozgi IT lager</h2>
  <p>HTML, CSS va JavaScript'ni 2 haftada o'rganing!</p>
  <a class="tugma" href="#">Ro'yxatdan o'tish</a>
</section>
```

```solution html
<style>
  @keyframes paydo {
    from { opacity: 0; transform: translateY(24px); }
    to { opacity: 1; transform: translateY(0); }
  }
  @keyframes nafas {
    0%, 100% { transform: scale(1); }
    50% { transform: scale(1.06); }
  }
  .banner {
    padding: 28px;
    border-radius: 16px;
    background-color: #1e1b4b;
    color: white;
    text-align: center;
    font-family: Arial, sans-serif;
  }
  .banner h2 { animation: paydo 0.6s ease-out both; }
  .banner p { animation: paydo 0.6s ease-out 0.2s both; }
  .tugma {
    display: inline-block;
    padding: 12px 24px;
    border-radius: 999px;
    background-color: #facc15;
    color: #1e1b4b;
    font-weight: bold;
    text-decoration: none;
    animation: nafas 1.6s ease-in-out infinite;
    transition: background-color 0.3s ease;
  }
  .tugma:hover {
    animation-play-state: paused;
    background-color: #fde047;
  }
  @media (prefers-reduced-motion: reduce) {
    * {
      animation: none !important;
      transition: none !important;
    }
  }
</style>
<section class="banner">
  <h2>Yozgi IT lager</h2>
  <p>HTML, CSS va JavaScript'ni 2 haftada o'rganing!</p>
  <a class="tugma" href="#">Ro'yxatdan o'tish</a>
</section>
```
