---
title: CSS Grid — to'r maket va konteyner xususiyatlari
part: flex-grid
summary: Grid nima va flexbox'dan farqi (ikki o'lchovli maket); display: grid; grid-template-columns va grid-template-rows; fr birligi; repeat(), minmax(), auto-fill va auto-fit; grid-auto-rows; gap (row-gap, column-gap); justify-items, align-items, place-items; justify-content va align-content
minutes: 30
w3s: css_grid css_grid_container css_grid_tracks css_grid_gap css_grid_align
---

Flexbox elementlarni **bitta** yo'nalish bo'yicha teradi: qator yoki ustun. Grid esa ikki o'lchovli: elementlar bir vaqtning o'zida ham ustunlar, ham qatorlar bo'yicha joylashadi — xuddi jadval yoki shaxmat taxtasi kabi. Sahifa maketi, rasm galereyasi, kartalar to'ri uchun grid eng qulay vosita.

## Qoidalar

1. Ota-elementga `display: grid;` beriladi — u **grid konteyner**, to'g'ridan-to'g'ri bolalari esa **grid elementlar** bo'ladi.
2. `grid-template-columns: 200px 1fr 1fr;` — ustunlar soni va kengligi; `grid-template-rows` — qatorlar balandligi. Qatorlar berilmasa, ular kontentga qarab avtomatik yaratiladi.
3. `fr` — bo'sh joyning ulushi: `1fr 2fr` — joy 1:2 nisbatda bo'linadi. `fr` qat'iy o'lchamlar (px) va `gap` dan keyin qolgan joyni bo'ladi.
4. `repeat(4, 1fr)` = `1fr 1fr 1fr 1fr`. `minmax(150px, 1fr)` — kamida 150px, ko'pi bilan bir ulush.
5. `repeat(auto-fill, minmax(150px, 1fr))` — sig'ganicha ustun yasaydi, media query'siz moslashadi. `auto-fit` — bir xil, lekin element kam bo'lsa bo'sh ustunlarni yig'ib, elementlarni cho'zadi.
6. `gap: 16px;` (yoki `row-gap`, `column-gap`) — qator va ustunlar orasidagi masofa. `grid-auto-rows: 100px;` — avtomatik yaratilgan qatorlar balandligi.
7. Hujayra ichida tekislash: `justify-items` (gorizontal), `align-items` (vertikal), qisqa — `place-items: center;`. Butun to'rni konteyner ichida tekislash: `justify-content`, `align-content` (to'r konteynerdan kichik bo'lganda).

## Birinchi grid

```html
<style>
  .g { display: grid; grid-template-columns: 120px 1fr 2fr; gap: 8px; font: 13px Arial; margin-bottom: 10px; }
  .g div { padding: 12px; background: #3b82f6; color: white; border-radius: 6px; }
</style>
<div class="g">
  <div>120px</div><div>1fr</div><div>2fr</div>
  <div>4</div><div>5</div><div>6</div>
  <div>7</div>
</div>
```

* uchta ustun: birinchisi qat'iy 120px; qolgan joy `1fr` va `2fr` ga — 1:2 nisbatda bo'lindi;
* qatorlar berilmagan — elementlar soniga qarab avtomatik uchta qator yaratildi;
* 7-element yangi qatorning birinchi hujayrasiga tushdi; to'rning qolgan joyi bo'sh.

## repeat, minmax, auto-fill va auto-fit

```html
<style>
  .r { display: grid; gap: 6px; margin-bottom: 12px; font: 12px Arial; }
  .r div { padding: 10px 4px; background: #22c55e; color: white; border-radius: 6px; text-align: center; }
  .r1 { grid-template-columns: repeat(4, 1fr); }
  .r2 { grid-template-columns: 100px repeat(2, minmax(80px, 1fr)) 100px; }
  .fill { grid-template-columns: repeat(auto-fill, minmax(90px, 1fr)); }
  .fit { grid-template-columns: repeat(auto-fit, minmax(90px, 1fr)); }
  .r p { grid-column: 1 / -1; margin: 0; color: #475569; }
</style>
<div class="r r1"><p>repeat(4, 1fr)</p><div>1</div><div>2</div><div>3</div><div>4</div></div>
<div class="r r2"><p>100px repeat(2, minmax(80px, 1fr)) 100px</p><div>100px</div><div>min 80</div><div>min 80</div><div>100px</div></div>
<div class="r fill"><p>auto-fill — bo'sh ustunlar saqlanadi</p><div>1</div><div>2</div><div>3</div></div>
<div class="r fit"><p>auto-fit — elementlar cho'ziladi</p><div>1</div><div>2</div><div>3</div></div>
```

* `repeat(4, 1fr)` — to'rtta teng ustun;
* `minmax(80px, 1fr)` — o'rtadagi ustunlar 80px dan torayib ketmaydi;
* `auto-fill` va `auto-fit` — oyna kengligiga qarab ustunlar soni o'zgaradi. Keng oynada farq ko'rinadi: `auto-fill` bo'sh ustunlarni joyida qoldiradi, `auto-fit` ularni yo'qotib uchta elementni butun kenglikka cho'zadi;
* yorliq `p` `grid-column: 1 / -1` bilan butun qatorni egalladi (52-dars).

Moslashuvchan kartalar uchun eng mashhur qator: `grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));`.

## Qatorlar va gap

```html
<style>
  .q { display: grid; grid-template-columns: repeat(3, 1fr); grid-template-rows: 60px 100px; grid-auto-rows: 40px;
       row-gap: 6px; column-gap: 20px; font: 12px Arial; }
  .q div { padding: 6px; background: #f97316; color: white; border-radius: 6px; }
</style>
<div class="q">
  <div>1-qator: 60px</div><div>2</div><div>3</div>
  <div>2-qator: 100px</div><div>5</div><div>6</div>
  <div>avto qator: 40px</div><div>8</div><div>9</div>
</div>
```

* birinchi ikki qator `grid-template-rows` dan: 60px va 100px;
* uchinchi qator ro'yxatda yo'q — u `grid-auto-rows: 40px` balandligini oldi;
* qatorlar orasida 6px, ustunlar orasida 20px.

## Tekislash

```html
<style>
  .t { display: inline-grid; grid-template-columns: repeat(2, 70px); grid-auto-rows: 60px; gap: 4px; margin: 4px; padding: 4px; background: #f1f5f9; vertical-align: top; font: 11px Arial; }
  .t div { padding: 4px 6px; background: #a855f7; color: white; border-radius: 4px; }
  .t p { grid-column: 1 / -1; margin: 0; height: auto; }
  .tc { width: 220px; height: 160px; grid-template-columns: repeat(2, 60px); grid-auto-rows: 40px; }
</style>
<div class="t"><div>stretch</div><div>2</div><div>3</div><div>4</div></div>
<div class="t" style="place-items: center;"><div>center</div><div>2</div><div>3</div><div>4</div></div>
<div class="t" style="justify-items: end; align-items: start;"><div>end/start</div><div>2</div><div>3</div><div>4</div></div>
<div class="t tc" style="justify-content: center; align-content: center;"><div>to'r</div><div>2</div><div>3</div><div>4</div></div>
<div class="t tc" style="justify-content: space-between; align-content: space-between;"><div>to'r</div><div>2</div><div>3</div><div>4</div></div>
```

* `stretch` (standart) — element hujayrani to'liq to'ldiradi;
* `place-items: center` — har element o'z hujayrasining markazida;
* `justify-items: end; align-items: start` — hujayraning o'ng yuqori burchagida;
* oxirgi ikki blokda to'r (2 × 60px) konteynerdan (220px) kichik — `justify-content` va `align-content` butun to'rni markazga yoki chetlarga joylashtirdi.

## Nima qilish kerak

1. Ikki o'lchovli maket (qator va ustunlar birga) uchun grid, bitta qator yoki ustun uchun flexbox tanlang.
2. Ustunlarni `fr` bilan bering — foiz va `calc` bilan hisoblash kerak bo'lmaydi.
3. Moslashuvchan kartalar uchun `repeat(auto-fill, minmax(200px, 1fr))` ni yodlab oling.
4. Oraliqlar uchun faqat `gap` ishlating.
5. **F12** → Elements'da konteyner yonidagi `grid` belgisini bosing — to'r chiziqlari va raqamlari ko'rinadi.

## O'zingizni tekshiring

```quiz
? Grid va flexbox'ning asosiy farqi?
- Grid eskiroq
+ Grid ikki o'lchovli (qator va ustun), flexbox bir o'lchovli
- Flexbox faqat matn uchun
- Grid faqat rasmlar uchun

? `grid-template-columns: 1fr 3fr;` — 400px li konteynerda (gap yo'q) ustunlar kengligi?
- 200px va 200px
+ 100px va 300px
- 1px va 3px
- 133px va 267px

? `repeat(3, 100px)` nimaga teng?
+ `100px 100px 100px`
- `300px`
- `100px 3`
- `3fr`

? Media query'siz, sig'ganicha ustun yasash uchun?
- `repeat(3, 1fr)`
+ `repeat(auto-fill, minmax(150px, 1fr))`
- `grid-auto-columns: 150px`
- `minmax(auto, 3)`

? Har bir elementni o'z hujayrasining markaziga qo'yish uchun konteynerga?
- `justify-content: center;`
+ `place-items: center;`
- `text-align: center;`
- `align-content: center;`
```

## Topshiriqlar

### 1. Uch teng ustun · Oson

Oltita blokni grid bilan uchta teng ustunga joylang (`repeat(3, 1fr)`), oraliq 12px.

```solution html
<style>
  .grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; }
  .grid div { padding: 20px; background: #dbeafe; border-radius: 8px; text-align: center; font-family: Arial; }
</style>
<div class="grid">
  <div>1</div><div>2</div><div>3</div><div>4</div><div>5</div><div>6</div>
</div>
```

### 2. Yon panel va kontent · Oson

Grid bilan ikki ustunli maket: chapda 200px yon panel, o'ngda qolgan joy (`200px 1fr`), oraliq 16px.

```solution html
<style>
  .maket { display: grid; grid-template-columns: 200px 1fr; gap: 16px; font-family: Arial; }
  .maket > * { padding: 14px; border-radius: 8px; }
  aside { background: #f1f5f9; }
  main { background: #e0f2fe; }
</style>
<div class="maket">
  <aside>Menyu</aside>
  <main>Asosiy kontent</main>
</div>
```

### 3. Moslashuvchan kartalar · O'rtacha

To'qqizta kartani `repeat(auto-fill, minmax(140px, 1fr))` bilan joylang: oraliq 12px, har karta 90px balandlikda (`grid-auto-rows`), kontent markazda (`place-items: center`).

```solution html
<style>
  .kartalar { display: grid; grid-template-columns: repeat(auto-fill, minmax(140px, 1fr)); grid-auto-rows: 90px; gap: 12px; place-items: center; }
  .kartalar div { width: 100%; height: 100%; display: grid; place-items: center; background: #ede9fe; border-radius: 10px; font-family: Arial; }
</style>
<div class="kartalar">
  <div>1</div><div>2</div><div>3</div><div>4</div><div>5</div><div>6</div><div>7</div><div>8</div><div>9</div>
</div>
```

### 4. Kalkulyator tugmalari · O'rtacha

Kalkulyator klaviaturasi yasang: 4 ustun (`repeat(4, 60px)`), qatorlar 50px (`grid-auto-rows`), oraliq 6px, 16 ta tugma (0–9, +, −, ×, ÷, =, C). To'r konteyner ichida markazda (`justify-content: center`).

```solution html
<style>
  .kalk { display: grid; grid-template-columns: repeat(4, 60px); grid-auto-rows: 50px; gap: 6px; justify-content: center; padding: 10px; background: #1e293b; border-radius: 12px; }
  .kalk button { border: none; border-radius: 8px; background: #334155; color: white; font: 18px Arial; }
  .kalk .amal { background: #f97316; }
</style>
<div class="kalk">
  <button type="button">7</button><button type="button">8</button><button type="button">9</button><button class="amal" type="button">÷</button>
  <button type="button">4</button><button type="button">5</button><button type="button">6</button><button class="amal" type="button">×</button>
  <button type="button">1</button><button type="button">2</button><button type="button">3</button><button class="amal" type="button">−</button>
  <button type="button">C</button><button type="button">0</button><button class="amal" type="button">=</button><button class="amal" type="button">+</button>
</div>
```

### 5. Haftalik jadval · Qiyin

Dars jadvali to'rini yasang: birinchi ustun 70px (soatlar), keyin 5 ta teng ustun (`70px repeat(5, 1fr)`), birinchi qator 36px (kun nomlari), qolganlari 50px (`grid-auto-rows`), oraliq 2px, konteyner fonida kulrang (oraliqlar chiziqdek ko'rinsin). Kun nomlari va soatlar qalin, markazda (`place-items: center`). Hammasi bo'lib 4 ta dars soati.

```solution html
<style>
  .jadval { display: grid; grid-template-columns: 70px repeat(5, 1fr); grid-template-rows: 36px; grid-auto-rows: 50px; gap: 2px; background: #cbd5e1; border: 2px solid #cbd5e1; border-radius: 8px; overflow: hidden; font: 13px Arial; place-items: stretch; }
  .jadval div { display: grid; place-items: center; background: white; }
  .jadval .bosh { background: #1e293b; color: white; font-weight: bold; }
  .jadval .soat { background: #f1f5f9; font-weight: bold; }
</style>
<div class="jadval">
  <div class="bosh"></div><div class="bosh">Du</div><div class="bosh">Se</div><div class="bosh">Chor</div><div class="bosh">Pay</div><div class="bosh">Ju</div>
  <div class="soat">8:30</div><div>Matematika</div><div>Ona tili</div><div>Fizika</div><div>Tarix</div><div>Ingliz tili</div>
  <div class="soat">9:20</div><div>Informatika</div><div>Matematika</div><div>Kimyo</div><div>Biologiya</div><div>Jismoniy tarbiya</div>
  <div class="soat">10:10</div><div>Ona tili</div><div>Geografiya</div><div>Matematika</div><div>Informatika</div><div>Adabiyot</div>
  <div class="soat">11:00</div><div>Tarix</div><div>Ingliz tili</div><div>Rus tili</div><div>Fizika</div><div>Tarbiya</div>
</div>
```
