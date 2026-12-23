---
title: Sahifa joylashuvi va moslashuvchan dizayn
part: tuzilma
summary: Joylashuv elementlari — header, nav, section, article, aside, footer; joylashuv usullari — float, flexbox, grid, CSS freymvorklar; moslashuvchan dizayn — viewport, moslashuvchan rasm va matn, media query
minutes: 35
w3s: html_layout html_layout_float html_layout_flexbox html_layout_grid html_responsive
---

Saytlarning ko'pchiligi bir xil qismlardan iborat: tepada sarlavha, menyu, o'rtada asosiy mazmun va yon panel, pastda pastki qism. Bu darsda shu qismlarni HTML'da belgilash, ularni CSS bilan joylashtirish va sahifani telefon, planshet va kompyuterga moslashtirish o'rganiladi.

## Qoidalar

1. Sahifa qismlari uchun maxsus teglar bor: `<header>`, `<nav>`, `<main>`, `<section>`, `<article>`, `<aside>`, `<footer>`.
2. Ustunlarni yonma-yon qo'yishning to'rt usuli: CSS freymvork, `float`, `flexbox`, `grid`. Yangi saytlarda **flexbox** va **grid** ishlatiladi.
3. Moslashuvchan (responsive) sahifa har qanday ekranda yaxshi ko'rinadi: kompyuter, planshet, telefon.
4. Moslashuvchan sahifa uchun `<head>` da `viewport` meta tegi bo'lishi shart.
5. Rasm konteynerdan chiqib ketmasligi uchun: `max-width: 100%; height: auto;`.
6. **Media query** ekran kengligiga qarab boshqa uslub beradi: `@media (max-width: 600px) { ... }`.

## Joylashuv elementlari

| Teg | Qism |
|---|---|
| `<header>` | Sahifa yoki bo'lim boshi: logo, sarlavha |
| `<nav>` | Asosiy menyu (havolalar) |
| `<main>` | Sahifaning asosiy mazmuni (bitta) |
| `<section>` | Mavzu bo'yicha bo'lim |
| `<article>` | Mustaqil maqola, yangilik, post |
| `<aside>` | Yon panel: qo'shimcha ma'lumot |
| `<footer>` | Pastki qism: mualliflik, aloqa |

```text
┌──────────────── header ────────────────┐
├───────────────── nav ──────────────────┤
├────────┬───────────────────────────────┤
│ aside  │  main: section / article      │
├────────┴───────────────────────────────┤
└──────────────── footer ────────────────┘
```

Bu teglarning ma'nosi 18-darsda batafsil o'rganiladi.

## Joylashuv usullari

**CSS freymvorklar** (Bootstrap, W3.CSS va boshqalar) — tayyor class'lar to'plami: ularni ulab, class nomlarini yozish kifoya. Bu darsda o'zimiz yozamiz.

### float

`float` bilan ustunlar chapga suriladi. Kamchiligi: keyingi elementlar ham ularning yoniga chiqib ketadi, shuning uchun `clear` kerak:

```html
<style>
  * { box-sizing: border-box; }
  .f-header, .f-footer { background-color: #475569; color: white; padding: 10px; text-align: center; }
  .f-nav { float: left; width: 30%; background-color: #e2e8f0; padding: 10px; }
  .f-article { float: left; width: 70%; background-color: #f8fafc; padding: 10px; }
  .f-footer { clear: both; }
</style>
<header class="f-header">Shaharlar</header>
<nav class="f-nav">
  <ul><li>Toshkent</li><li>Samarqand</li><li>Buxoro</li></ul>
</nav>
<article class="f-article">
  <h2>Toshkent</h2>
  <p>O'zbekistonning poytaxti va eng katta shahri.</p>
</article>
<footer class="f-footer">Pastki qism</footer>
```

* `box-sizing: border-box` — padding kenglikka qo'shilmaydi, shunda 30% + 70% aniq 100% bo'ladi;
* `clear: both` — footer float'lardan keyin yangi qatordan boshlanadi.

### flexbox

Ota elementga `display: flex` yoziladi — ichidagi elementlar bir qatorga tiziladi:

```html
<style>
  .x-header, .x-footer { background-color: #0f766e; color: white; padding: 10px; text-align: center; }
  .x-asosiy { display: flex; }
  .x-nav { flex: 1; background-color: #ccfbf1; padding: 10px; }
  .x-article { flex: 3; background-color: #f0fdfa; padding: 10px; }
</style>
<header class="x-header">Shaharlar</header>
<div class="x-asosiy">
  <nav class="x-nav">
    <ul><li>Toshkent</li><li>Samarqand</li></ul>
  </nav>
  <article class="x-article">
    <h2>Toshkent</h2>
    <p>Flexbox'da ustunlar balandligi o'zi tenglashadi.</p>
  </article>
</div>
<footer class="x-footer">Pastki qism</footer>
```

`flex: 1` va `flex: 3` — bo'sh joy 1:3 nisbatda bo'linadi: menyu 25%, maqola 75%.

### grid

Grid'da butun sahifa jadval kabi qator va ustunlarga bo'linadi. `grid-template-areas` bilan har bir qismning joyi nomi bilan beriladi:

```html
<style>
  .g-sahifa {
    display: grid;
    grid-template-columns: 1fr 3fr;
    grid-template-areas:
      "header header"
      "menyu  asosiy"
      "footer footer";
    gap: 8px;
  }
  .g-sahifa header { grid-area: header; background-color: #7c3aed; color: white; padding: 10px; }
  .g-sahifa nav    { grid-area: menyu;  background-color: #ede9fe; padding: 10px; }
  .g-sahifa main   { grid-area: asosiy; background-color: #f5f3ff; padding: 10px; }
  .g-sahifa footer { grid-area: footer; background-color: #7c3aed; color: white; padding: 10px; }
</style>
<div class="g-sahifa">
  <header>Sarlavha</header>
  <nav>Menyu</nav>
  <main>Asosiy mazmun</main>
  <footer>Pastki qism</footer>
</div>
```

* `grid-template-columns: 1fr 3fr` — ikki ustun, 1:3 nisbatda;
* `grid-template-areas` — har bir qatorda qaysi qism qayerda turishi;
* `grid-area: header` — element shu nomli joyga qo'yiladi.

## Moslashuvchan dizayn

Moslashuvchan sahifa ekran o'lchamiga qarab o'zgaradi: kompyuterda ustunlar yonma-yon, telefonda ustma-ust.

### 1. viewport

Har bir sahifaning `<head>` ida:

```htm
<meta name="viewport" content="width=device-width, initial-scale=1.0">
```

### 2. Moslashuvchan rasm

`max-width: 100%` — rasm konteynerdan katta bo'lmaydi, lekin o'z o'lchamidan ham kattalashmaydi:

```html
<img src="/static/img/frontend/manzara.svg" alt="Tog'lar" style="max-width: 100%; height: auto;">
<p>Natija oynasini «telefon» ko'rinishiga o'tkazing — rasm kichrayadi.</p>
```

`width: 100%` yozilsa, rasm konteyner kengligiga cho'ziladi — kichik rasm katta ekranda xira bo'lishi mumkin. Shuning uchun ko'pincha `max-width` afzal.

### 3. Moslashuvchan matn

`vw` birligi — ekran (viewport) kengligining foizi: `10vw` = ekran kengligining 10%:

```html
<h1 style="font-size: 8vw;">Bu sarlavha ekran bilan kattalashadi</h1>
<p style="font-size: 3vw;">Natija oynasi kengligini o'zgartiring.</p>
```

### 4. Media query

Media query — shartli CSS: «ekran 600px dan tor bo'lsa, shu uslubni qo'lla»:

```html
<style>
  .ustunlar { display: flex; gap: 8px; }
  .ustunlar div { flex: 1; padding: 12px; background-color: #fde68a; }
  @media (max-width: 600px) {
    .ustunlar { flex-direction: column; }
  }
</style>
<div class="ustunlar">
  <div>Birinchi ustun</div>
  <div>Ikkinchi ustun</div>
  <div>Uchinchi ustun</div>
</div>
<p>Kompyuterda ustunlar yonma-yon, telefon ko'rinishida — ustma-ust.</p>
```

* `@media (max-width: 600px)` — ekran kengligi 600px va undan kam bo'lsa;
* `flex-direction: column` — elementlar ustma-ust tiziladi.

Moslashuvchan dizayn CSS kursining oxirgi darsida batafsil o'rganiladi.

## Nima qilish kerak

1. Saytingiz sahifasini qismlarga bo'ling: `<header>`, `<nav>`, `<main>`, `<footer>`.
2. `<main>` ichida asosiy mazmun va `<aside>` yon panelni flexbox bilan yonma-yon qo'ying.
3. Hamma rasmlarga `max-width: 100%; height: auto;` bering.
4. Media query yozing: 600px dan tor ekranda yon panel asosiy mazmun ostiga tushsin.
5. Brauzerda **F12** → qurilma belgisi (**Ctrl+Shift+M**) bilan sahifani telefon o'lchamida tekshiring.

## O'zingizni tekshiring

```quiz
? Sahifaning asosiy menyusi uchun qaysi teg?
- `<menu>`
+ `<nav>`
- `<aside>`
- `<header>`

? Yon panel (qo'shimcha ma'lumot) uchun qaysi teg?
- `<section>`
- `<footer>`
+ `<aside>`
- `<side>`

? Rasm konteynerdan katta bo'lmasligi uchun?
- `width: auto;`
+ `max-width: 100%; height: auto;`
- `float: left;`
- `size: 100%;`

? `@media (max-width: 600px) { ... }` qachon ishlaydi?
- Ekran 600px dan keng bo'lsa
+ Ekran kengligi 600px va undan kam bo'lsa
- Har doim
- Faqat chop etishda

? `flex: 1` va `flex: 3` bo'lgan ikki ustun qanday bo'linadi?
- Teng
+ 25% va 75%
- 1px va 3px
- 10% va 30%

? Float'lardan keyingi element yangi qatordan boshlanishi uchun?
- `float: none;`
+ `clear: both;`
- `display: block;`
- `margin: auto;`
```

## Topshiriqlar

### 1. Sahifa skeleti · Oson

Sahifa skeletini yozing: `<header>` (sayt nomi), `<nav>` (3 ta havola), `<main>` (sarlavha va paragraf), `<footer>` (© belgisi bilan yil). Uslub shart emas.

```solution html
<header><h1>Mening saytim</h1></header>
<nav>
  <a href="#">Bosh sahifa</a> |
  <a href="#">Maqolalar</a> |
  <a href="#">Aloqa</a>
</nav>
<main>
  <h2>Xush kelibsiz</h2>
  <p>Bu saytda men o'rgangan narsalar haqida yozaman.</p>
</main>
<footer>&copy; 2026 Mening saytim</footer>
```

### 2. Moslashuvchan rasm · Oson

`manzara.svg` rasmini moslashuvchan qiling, uning ostiga 5vw o'lchamli sarlavha yozing.

```solution html
<img src="/static/img/frontend/manzara.svg" alt="Tog'lar va quyosh" style="max-width: 100%; height: auto;">
<h2 style="font-size: 5vw;">Tog'lar manzarasi</h2>
```

### 3. Ikki ustun flexbox bilan · O'rtacha

Flexbox bilan ikki ustunli joylashuv: chapda `<aside>` (1 qism, foni `#fef3c7`, ichida ro'yxat), o'ngda `<main>` (3 qism, foni `#f8fafc`, ichida sarlavha va paragraf). Ustunlar orasida 10px bo'shliq.

```solution html
<style>
  .qator { display: flex; gap: 10px; }
  .qator aside { flex: 1; background-color: #fef3c7; padding: 10px; }
  .qator main { flex: 3; background-color: #f8fafc; padding: 10px; }
</style>
<div class="qator">
  <aside>
    <ul><li>HTML</li><li>CSS</li><li>JavaScript</li></ul>
  </aside>
  <main>
    <h2>HTML</h2>
    <p>HTML sahifa tuzilishini yozadi.</p>
  </main>
</div>
```

### 4. Telefonga moslash · O'rtacha

Uchta kartochkani flexbox bilan yonma-yon qo'ying. Media query yozing: 500px dan tor ekranda kartochkalar ustma-ust tushsin.

```solution html
<style>
  .kartalar { display: flex; gap: 10px; }
  .kartalar div { flex: 1; padding: 15px; background-color: #dbeafe; }
  @media (max-width: 500px) {
    .kartalar { flex-direction: column; }
  }
</style>
<div class="kartalar">
  <div>Matematika</div>
  <div>Fizika</div>
  <div>Informatika</div>
</div>
```

### 5. Grid bilan sahifa · Qiyin

Grid bilan to'liq sahifa joylashuvi yozing:

* qismlar: `header`, `nav`, `main`, `aside`, `footer`;
* kompyuterda: tepada header, keyin nav — main — aside uch ustunda (`1fr 3fr 1fr`), pastda footer;
* 600px dan tor ekranda: hamma qismlar bitta ustunda, tartib — header, nav, main, aside, footer;
* har bir qismning foni har xil, padding 10px, orasida 6px bo'shliq.

```solution html
<style>
  .sahifa {
    display: grid;
    grid-template-columns: 1fr 3fr 1fr;
    grid-template-areas:
      "header header header"
      "nav    main   aside"
      "footer footer footer";
    gap: 6px;
  }
  .sahifa > * { padding: 10px; }
  .sahifa header { grid-area: header; background-color: #1e3a8a; color: white; }
  .sahifa nav    { grid-area: nav;    background-color: #dbeafe; }
  .sahifa main   { grid-area: main;   background-color: #f8fafc; }
  .sahifa aside  { grid-area: aside;  background-color: #fef9c3; }
  .sahifa footer { grid-area: footer; background-color: #1e3a8a; color: white; }
  @media (max-width: 600px) {
    .sahifa {
      grid-template-columns: 1fr;
      grid-template-areas: "header" "nav" "main" "aside" "footer";
    }
  }
</style>
<div class="sahifa">
  <header>Bilimdon</header>
  <nav>Menyu</nav>
  <main>
    <h2>Asosiy mazmun</h2>
    <p>Bu yerda maqola matni.</p>
  </main>
  <aside>Yon panel</aside>
  <footer>Pastki qism</footer>
</div>
```
