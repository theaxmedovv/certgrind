---
title: CSS Grid
part: css-joylashuv
summary: display grid, ustun va qatorlar, fr birligi, repeat, gap, elementni bir nechta katakka cho'zish, grid-template-areas, avtomatik moslashuvchan to'r
minutes: 35
---

Flexbox elementlarni **bir yo'nalishda** — qator yoki ustun bo'ylab teradi. **Grid** esa ikki o'lchamli: u sahifani jadval kabi ustun va qatorlarga bo'ladi, elementlarni esa istalgan katakka joylaydi. Rasmlar galereyasi, kartochkalar to'ri, butun sahifa tuzilishi (sarlavha, yon panel, asosiy qism, pastki qism) — Grid'ning ishi.

## Qoidalar

1. Grid ota-onaga yoqiladi: `display: grid`. Bolalari avtomatik ravishda kataklarga joylashadi.
2. Ustunlar `grid-template-columns`, qatorlar `grid-template-rows` bilan beriladi.
3. `fr` — bo'sh joyning ulushi: `1fr 2fr` — ikkinchi ustun birinchisidan ikki barobar keng.
4. Takrorlanadigan ustunlar uchun `repeat()`: `repeat(3, 1fr)` = `1fr 1fr 1fr`.
5. Kataklar orasidagi masofa `gap` bilan beriladi (`row-gap`, `column-gap` alohida ham bor).
6. Elementni bir nechta katakka cho'zish: `grid-column: span 2` yoki `grid-column: 1 / 3` (chiziq raqamlari bilan).
7. Sahifa tuzilishi uchun `grid-template-areas` ishlatiladi — sohalarga nom berib, ularni «rasm» kabi chizasiz.
8. `repeat(auto-fit, minmax(200px, 1fr))` — media querysiz moslashuvchan to'r: ustunlar soni ekran kengligiga qarab o'zi o'zgaradi.

## display: grid va ustunlar

```html
<style>
  .tor { display: grid; grid-template-columns: 100px 1fr 2fr; gap: 10px; font-family: Arial, sans-serif; }
  .tor div { padding: 14px; background-color: #ddd6fe; border-radius: 8px; text-align: center; }
</style>
<div class="tor">
  <div>100px</div>
  <div>1fr</div>
  <div>2fr</div>
  <div>4</div>
  <div>5</div>
  <div>6</div>
</div>
```

Uchta ustun berildi — to'rtinchi element avtomatik ravishda **yangi qatorga** o'tdi. Birinchi ustun doim 100px, qolgan joy esa 1:2 nisbatda bo'lindi.

## repeat va gap

```html
<style>
  .galereya { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; }
  .galereya div { aspect-ratio: 1; display: flex; align-items: center; justify-content: center; font-size: 28px; background-color: #fef3c7; border-radius: 8px; }
</style>
<div class="galereya">
  <div>🍎</div><div>🍐</div><div>🍊</div><div>🍋</div>
  <div>🍉</div><div>🍇</div><div>🍓</div><div>🍒</div>
</div>
```

`repeat(4, 1fr)` ni `repeat(3, 1fr)` ga o'zgartiring. `aspect-ratio: 1` har bir katakni kvadrat qiladi.

## Elementni cho'zish: span va chiziqlar

Grid'dagi ustunlar orasida **chiziqlar** bor va ular 1 dan boshlab raqamlanadi. 3 ustunli to'rda chiziqlar: 1, 2, 3, 4.

```text
 chiziq: 1      2      3      4
         | ust1 | ust2 | ust3 |
```

```html
<style>
  .tor { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; font-family: Arial, sans-serif; }
  .tor div { padding: 14px; background-color: #bae6fd; border-radius: 8px; }
  .keng { grid-column: span 2; background-color: #38bdf8; }
  .butun { grid-column: 1 / 4; background-color: #0284c7; color: white; }
  .baland { grid-row: span 2; background-color: #7dd3fc; }
</style>
<div class="tor">
  <div class="butun">grid-column: 1 / 4 — 1-chiziqdan 4-chiziqqacha</div>
  <div class="baland">grid-row: span 2</div>
  <div class="keng">grid-column: span 2</div>
  <div>oddiy</div>
  <div>oddiy</div>
</div>
```

`grid-column: 1 / -1` — «birinchi chiziqdan oxirgisigacha», ya'ni butun kenglik. Ustunlar soni o'zgarsa ham ishlayveradi.

## grid-template-areas: sahifa tuzilishi

Sohalarga nom bering va ularni qo'shtirnoq ichida «chizing». Har bir qo'shtirnoq — bitta qator:

```html
<style>
  .sahifa {
    display: grid;
    grid-template-columns: 140px 1fr;
    grid-template-areas:
      "tepa  tepa"
      "yon   asosiy"
      "past  past";
    gap: 8px;
    font-family: Arial, sans-serif;
  }
  .sahifa > * { padding: 14px; border-radius: 8px; margin: 0; }
  header { grid-area: tepa; background-color: #0f766e; color: white; }
  aside { grid-area: yon; background-color: #ccfbf1; }
  main { grid-area: asosiy; background-color: #f0fdfa; }
  footer { grid-area: past; background-color: #134e4a; color: white; }
</style>
<div class="sahifa">
  <header>header</header>
  <aside>aside — yon panel</aside>
  <main>main — asosiy mazmun. Bu yerda maqola matni bo'ladi.</main>
  <footer>footer</footer>
</div>
```

`grid-area` qaysi soha qaysi elementga tegishli ekanini aytadi. Tuzilishni o'zgartirish uchun HTML'ga tegmasdan faqat «rasm»ni qayta chizish kifoya: `"yon asosiy"` ni `"asosiy yon"` qilib ko'ring.

## Avtomatik moslashuvchan to'r

Bu — Grid'ning eng foydali «sehrli» qatori:

```css
grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
```

* `minmax(160px, 1fr)` — ustun 160px dan tor bo'lmaydi, lekin bo'sh joy bo'lsa kengayadi;
* `auto-fit` — sig'gancha ustun yaratadi.

```html
<style>
  .kartalar { display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 12px; font-family: Arial, sans-serif; }
  .karta { padding: 16px; border: 1px solid #e5e7eb; border-radius: 12px; }
  .karta h4 { margin: 0 0 6px; }
  .karta p { margin: 0; color: #6b7280; font-size: 14px; }
</style>
<div class="kartalar">
  <div class="karta"><h4>HTML</h4><p>Sahifa skeleti</p></div>
  <div class="karta"><h4>CSS</h4><p>Ko'rinish va dizayn</p></div>
  <div class="karta"><h4>Flexbox</h4><p>Bir o'lchamli joylashuv</p></div>
  <div class="karta"><h4>Grid</h4><p>Ikki o'lchamli to'r</p></div>
</div>
```

Ko'rinish panelidagi **Telefon** tugmasini bosing — kartochkalar o'zi bitta-bitta ustunga tizildi, bitta ham media query yozmadik.

!!! tip "Flexbox yoki Grid?"
    Bitta qator yoki ustun (menyu, tugmalar, kartochka ichi) — **Flexbox**. Qator **va** ustun bir vaqtda (galereya, kartochkalar to'ri, sahifa tuzilishi) — **Grid**. Ko'pincha ikkalasi birga ishlatiladi: sahifa Grid bilan, uning ichidagi bo'laklar Flexbox bilan. Mashq qilish uchun: [cssgridgarden.com](https://cssgridgarden.com/) o'yini.

## Nima qilish kerak

1. Sahifangizni `grid-template-areas` bilan bo'laklarga bo'ling: `header`, `main`, `aside` (bo'lsa), `footer`.
2. Kartochkalar blokini `display: grid` qiling va `repeat(auto-fit, minmax(200px, 1fr))` bilan moslashuvchan to'r yasang.
3. Kataklar orasini `gap` bilan bering.
4. Eng muhim kartochkani `grid-column: span 2` bilan kengroq qiling.
5. Oynani toraytirib, kartochkalar qanday qayta tizilishini kuzating.
6. CSS Grid Garden o'yinini o'ting.

## O'zingizni tekshiring

```quiz
? `grid-template-columns: 1fr 1fr 1fr;` ni qisqaroq qanday yozish mumkin?
- `columns: 3;`
+ `grid-template-columns: repeat(3, 1fr);`
- `grid-template-columns: 3fr;`
- `grid: 3;`
> `3fr` — bitta ustun, u butun joyni egallaydi.

? `1fr 2fr` ustunlarda ikkinchi ustun qanday?
- Birinchisidan 2px keng
+ Birinchisidan ikki barobar keng
- Birinchisi bilan teng
- 2 ta ustunga bo'linadi

? Elementni ikki ustunga cho'zish uchun nima yoziladi?
+ `grid-column: span 2;`
- `grid-width: 2;`
- `colspan: 2;`
- `grid-row: span 2;`
> `grid-row: span 2` elementni ikki **qator**ga cho'zadi.

? 4 ustunli to'rda `grid-column: 1 / -1` nimani bildiradi?
- Faqat birinchi ustunni
+ Birinchi chiziqdan oxirgi chiziqqacha, ya'ni butun kenglikni
- Elementni yashirishni
- Teskari tartibni

? Media querysiz moslashuvchan kartochkalar to'ri qaysi?
- `grid-template-columns: 200px 200px 200px;`
+ `grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));`
- `grid-template-columns: auto;`
- `display: flex;`

? Qaysi holatda Grid Flexbox'dan qulayroq?
- Bir qatordagi 3 ta tugmani markazlashda
+ Qator va ustunlardan iborat galereyada
- Logotip va menyuni ikki chetga qo'yishda
- Matnni o'rtaga qo'yishda
```

## Topshiriqlar

### 1. Uch ustun · Oson

Oltita blokni Grid bilan 3 ta teng ustunga tering, oralig'i 10px bo'lsin.

```html
<div class="tor">
  <div>1</div><div>2</div><div>3</div>
  <div>4</div><div>5</div><div>6</div>
</div>
```

```solution html
<style>
  .tor {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 10px;
  }
  .tor div {
    padding: 16px;
    background-color: #e0e7ff;
    text-align: center;
  }
</style>
<div class="tor">
  <div>1</div><div>2</div><div>3</div>
  <div>4</div><div>5</div><div>6</div>
</div>
```

### 2. Yon panelli sahifa · Oson

Ikki ustunli tuzilish yasang: chapdagi `aside` 180px, o'ngdagi `main` qolgan hamma joyni egallasin (`fr`). Oralig'i 16px.

```html
<div class="sahifa">
  <aside>Bo'limlar</aside>
  <main>Asosiy mazmun</main>
</div>
```

```solution html
<style>
  .sahifa {
    display: grid;
    grid-template-columns: 180px 1fr;
    gap: 16px;
  }
  aside { background-color: #fef3c7; padding: 12px; }
  main { background-color: #ecfeff; padding: 12px; }
</style>
<div class="sahifa">
  <aside>Bo'limlar</aside>
  <main>Asosiy mazmun</main>
</div>
```

### 3. Galereya · O'rtacha

Rasmlar galereyasini yasang: 3 ta teng ustun, oralig'i 8px; birinchi rasm 2 ustun **va** 2 qatorni egallasin. Rasmlar katakni to'liq to'ldirsin (`width: 100%`, `height: 100%`, `object-fit: cover`).

```html
<div class="galereya">
  <img class="katta" src="/static/img/frontend/manzara.svg" alt="Manzara">
  <img src="/static/img/frontend/mushuk.svg" alt="Mushuk">
  <img src="/static/img/frontend/olma.svg" alt="Olma">
  <img src="/static/img/frontend/avatar.svg" alt="Avatar">
  <img src="/static/img/frontend/olma.svg" alt="Yana olma">
</div>
```

```solution html
<style>
  .galereya {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 8px;
  }
  .galereya img {
    display: block;
    width: 100%;
    height: 100%;
    object-fit: cover;
    border-radius: 8px;
    background-color: #f1f5f9;
  }
  .katta {
    grid-column: span 2;
    grid-row: span 2;
  }
</style>
<div class="galereya">
  <img class="katta" src="/static/img/frontend/manzara.svg" alt="Manzara">
  <img src="/static/img/frontend/mushuk.svg" alt="Mushuk">
  <img src="/static/img/frontend/olma.svg" alt="Olma">
  <img src="/static/img/frontend/avatar.svg" alt="Avatar">
  <img src="/static/img/frontend/olma.svg" alt="Yana olma">
</div>
```

### 4. Moslashuvchan kartochkalar · O'rtacha

Kartochkalar to'rini media querysiz yasang: har bir kartochka kamida 150px, bo'sh joy bo'lsa kengayadi, ustunlar soni oynaga qarab o'zgaradi. «Telefon» rejimida tekshiring.

```html
<div class="kartalar">
  <div class="karta">Matematika</div>
  <div class="karta">Fizika</div>
  <div class="karta">Kimyo</div>
  <div class="karta">Biologiya</div>
  <div class="karta">Tarix</div>
</div>
```

```solution html
<style>
  .kartalar {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
    gap: 12px;
  }
  .karta {
    padding: 20px;
    border: 1px solid #e5e7eb;
    border-radius: 10px;
    text-align: center;
    font-family: Arial, sans-serif;
  }
</style>
<div class="kartalar">
  <div class="karta">Matematika</div>
  <div class="karta">Fizika</div>
  <div class="karta">Kimyo</div>
  <div class="karta">Biologiya</div>
  <div class="karta">Tarix</div>
</div>
```

### 5. Boshqaruv paneli · Qiyin

`grid-template-areas` bilan boshqaruv paneli (dashboard) tuzilishini yasang:

* 3 ta ustun: `200px 1fr 1fr`;
* 1-qator: `tepa` butun kenglikda;
* 2- va 3-qatorlar: chapda `menyu` (ikki qatorni egallaydi), o'ngda yuqorida ikkita statistika kartochkasi (`stat1`, `stat2`), pastda `jadval` ikki ustunni egallaydi;
* 4-qator: `past` butun kenglikda;
* har bir sohaning foni har xil, oralig'i 10px;
* bonus: `menyu` ichidagi havolalarni Flexbox bilan ustun qilib tering.

```html
<div class="panel">
  <header>Boshqaruv paneli</header>
  <nav>
    <a href="#">Asosiy</a>
    <a href="#">O'quvchilar</a>
    <a href="#">Sozlamalar</a>
  </nav>
  <section class="stat1">O'quvchilar: 128</section>
  <section class="stat2">Bugun kirganlar: 45</section>
  <section class="jadval">So'nggi natijalar jadvali</section>
  <footer>© 2026 Bilimdon</footer>
</div>
```

```solution html
<style>
  .panel {
    display: grid;
    grid-template-columns: 200px 1fr 1fr;
    grid-template-areas:
      "tepa  tepa   tepa"
      "menyu stat1  stat2"
      "menyu jadval jadval"
      "past  past   past";
    gap: 10px;
    font-family: Arial, sans-serif;
  }
  .panel > * {
    padding: 14px;
    border-radius: 8px;
  }
  header { grid-area: tepa; background-color: #1e3a8a; color: white; font-weight: bold; }
  nav {
    grid-area: menyu;
    display: flex;
    flex-direction: column;
    gap: 8px;
    background-color: #dbeafe;
  }
  nav a { color: #1e3a8a; text-decoration: none; }
  .stat1 { grid-area: stat1; background-color: #dcfce7; }
  .stat2 { grid-area: stat2; background-color: #fef9c3; }
  .jadval { grid-area: jadval; background-color: #f3f4f6; min-height: 100px; }
  footer { grid-area: past; background-color: #e5e7eb; text-align: center; }
</style>
<div class="panel">
  <header>Boshqaruv paneli</header>
  <nav>
    <a href="#">Asosiy</a>
    <a href="#">O'quvchilar</a>
    <a href="#">Sozlamalar</a>
  </nav>
  <section class="stat1">O'quvchilar: 128</section>
  <section class="stat2">Bugun kirganlar: 45</section>
  <section class="jadval">So'nggi natijalar jadvali</section>
  <footer>© 2026 Bilimdon</footer>
</div>
```
