---
title: Sayt maketi — sarlavha, menyu, kontent, yon panel va pastki qism
part: qiymatlar
summary: Odatiy sayt bo'limlari va semantik teglar (header, nav, main, aside, footer); bir, ikki va uch ustunli maketlar; flexbox bilan ustunlar; teng bo'lmagan ustunlar; tor ekranda ustunlarni ustma-ust qo'yish; pastki qismni sahifa pastiga yopishtirish
minutes: 30
w3s: css_website_layout
---

Ko'pchilik saytlar bir xil skeletga ega: tepada sarlavha (logotip, nom), uning ostida menyu, o'rtada asosiy kontent (ba'zan yon panel bilan) va eng pastda pastki qism (aloqa, mualliflik huquqi). Bu darsda shu skeletni CSS bilan qurish va uni tor ekranga moslashtirish o'rganiladi.

## Qoidalar

1. Bo'limlarni semantik teglar bilan yozing: `<header>`, `<nav>`, `<main>`, `<aside>`, `<footer>` — HTML darslaridan tanish.
2. Maket konteyneri: `max-width` va `margin: 0 auto` — keng ekranda sayt markazda, juda cho'zilib ketmaydi.
3. Ustunlarni yonma-yon qo'yish uchun ota-elementga `display: flex`; ustunlar orasidagi masofa — `gap`.
4. Teng ustunlar: har biriga `flex: 1`. Teng bo'lmaganlar: `flex: 1` va `flex: 3` (1:3 nisbat) yoki aniq kenglik (`width: 220px`) + `flex: 1`.
5. Tor ekranda ustunlar ustma-ust turishi kerak: `@media (max-width: 600px) { .qator { flex-direction: column; } }`.
6. Pastki qism kontent kam bo'lsa ham sahifa pastida turishi uchun: tashqi konteyner `display: flex; flex-direction: column; min-height: 100vh;`, `main` ga `flex: 1`.
7. Hammaga `box-sizing: border-box` bering — foiz va padding bilan ishlaganda ustunlar sig'adi.

## Sarlavha va menyu

```html
<style>
  * { box-sizing: border-box; }
  .s-header { background: #0f766e; color: white; text-align: center; padding: 18px; font-family: Arial; }
  .s-header h1 { margin: 0; font-size: 26px; }
  .s-header p { margin: 4px 0 0; color: #ccfbf1; }
  .s-nav { display: flex; background: #134e4a; font-family: Arial; }
  .s-nav a { padding: 12px 16px; color: white; text-decoration: none; }
  .s-nav a:hover { background: #0f766e; }
</style>
<header class="s-header">
  <h1>Bilimdon maktabi</h1>
  <p>Dasturlash va dizayn darslari</p>
</header>
<nav class="s-nav">
  <a href="#">Bosh sahifa</a><a href="#">Kurslar</a><a href="#">Ustozlar</a><a href="#">Aloqa</a>
</nav>
```

* sarlavha — markazdagi nom va shior, fon rangi bilan ajratilgan;
* menyu — flex qator (22-dars), havolalarda katta padding.

## Ustunlar

```html
<style>
  * { box-sizing: border-box; }
  .qator { display: flex; gap: 12px; margin-bottom: 12px; font-family: Arial; }
  .ustun { flex: 1; padding: 14px; background: #e0f2fe; border-radius: 8px; }
  .yon { flex: 1; background: #fef3c7; }
  .asos { flex: 3; background: #f1f5f9; }
  .qat { flex: 0 0 160px; background: #fce7f3; }
  @media (max-width: 560px) { .qator { flex-direction: column; } }
</style>
<div class="qator">
  <div class="ustun">1/3</div><div class="ustun">1/3</div><div class="ustun">1/3</div>
</div>
<div class="qator">
  <div class="ustun yon">flex: 1</div><div class="ustun asos">flex: 3 — asosiy kontent uch baravar keng</div>
</div>
<div class="qator">
  <div class="ustun qat">qat'iy 160px</div><div class="ustun">qolgan hamma joy (flex: 1)</div>
</div>
```

* `flex: 1` ustunlari bo'sh joyni teng bo'lishdi;
* `flex: 1` va `flex: 3` — joy 1:3 nisbatda bo'lindi (yon panel + kontent);
* `flex: 0 0 160px` — o'smaydi, qisqarmaydi, doim 160px (flex qisqa yozuvi 50-darsda);
* natija oynasini 560px dan toraytiring — hamma qatorlar ustma-ust bo'ladi.

## To'liq maket

```html
<style>
  * { box-sizing: border-box; }
  .sayt { display: flex; flex-direction: column; min-height: 420px; font-family: Arial; border: 1px solid #cbd5e1; }
  .sayt header { background: #1e293b; color: white; padding: 14px 18px; }
  .sayt header strong { font-size: 20px; }
  .sayt nav { display: flex; gap: 4px; background: #334155; padding: 0 10px; }
  .sayt nav a { color: #e2e8f0; text-decoration: none; padding: 10px 12px; }
  .sayt nav a:hover { background: #475569; }
  .tana { flex: 1; display: flex; gap: 16px; width: 100%; max-width: 900px; margin: 0 auto; padding: 16px; }
  .sayt main { flex: 3; }
  .sayt aside { flex: 1; background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 12px; }
  .sayt footer { background: #0f172a; color: #94a3b8; text-align: center; padding: 12px; font-size: 14px; }
  @media (max-width: 600px) { .tana { flex-direction: column; } }
</style>
<div class="sayt">
  <header><strong>Bilimdon</strong></header>
  <nav><a href="#">Bosh sahifa</a><a href="#">Darslar</a><a href="#">Aloqa</a></nav>
  <div class="tana">
    <main>
      <h2>Xush kelibsiz!</h2>
      <p>Bu asosiy kontent. U yon paneldan uch baravar keng. Kontent kam bo'lsa ham, pastki qism sahifa pastida turadi.</p>
    </main>
    <aside>
      <h3>Yangiliklar</h3>
      <p>Yangi CSS darslari qo'shildi.</p>
    </aside>
  </div>
  <footer>© 2026 Bilimdon maktabi</footer>
</div>
```

* `.sayt` — ustun yo'nalishidagi flex: sarlavha, menyu, tana va pastki qism ustma-ust;
* `.tana { flex: 1; }` — qolgan hamma balandlikni oldi, shuning uchun pastki qism pastga surildi (haqiqiy saytda `min-height: 100vh` yoziladi, bu yerda natija oynasi uchun 420px);
* `.tana` o'zi ham flex qator: `main` (3) va `aside` (1);
* tor ekranda `main` va `aside` ustma-ust turadi.

## Nima qilish kerak

1. Saytingiz skeletini avval qog'ozda chizing: qaysi bo'limlar, nechta ustun.
2. HTML'ni semantik teglar bilan yozing, keyin har bo'limga fon rangi berib, joylashuvni tekshiring.
3. Ustunlarni flex bilan quring va bitta `@media` bilan tor ekranda ustma-ust qiling.
4. Pastki qismni pastga yopishtirish uchun `min-height: 100vh` + `flex: 1` usulini qo'llang.
5. Natija oynasi kengligini 320px dan 1200px gacha o'zgartirib, maket buzilmasligini tekshiring.

## O'zingizni tekshiring

```quiz
? Saytning asosiy kontenti uchun qaysi semantik teg?
- `<section>`
+ `<main>`
- `<aside>`
- `<div class="main">`

? Ikki ustun 1:3 nisbatda bo'lishi uchun?
- `width: 1; width: 3;`
+ `flex: 1;` va `flex: 3;`
- `flex: 25%;` va `flex: 75%;` ning o'zi yetadi
- `gap: 1 3;`

? Tor ekranda flex ustunlarni ustma-ust qilish uchun?
- `flex-wrap: nowrap;`
+ `flex-direction: column;`
- `display: inline;`
- `float: none;`

? Kontent kam bo'lsa ham pastki qism sahifa pastida turishi uchun `main` ga nima beriladi (konteyner — ustunli flex, `min-height: 100vh`)?
- `height: 100%;`
+ `flex: 1;`
- `position: fixed;`
- `margin-bottom: auto;`

? `flex: 0 0 200px;` ustun haqida qaysi gap to'g'ri?
+ Doim 200px: o'smaydi va qisqarmaydi
- 200px dan boshlab o'sadi
- 200px gacha qisqaradi
- Ko'rinmaydi
```

## Topshiriqlar

### 1. Sarlavha, kontent, pastki qism · Oson

Uch bo'limli sahifa yozing: `header` (to'q fon, markazda nom), `main` (padding 16px, ikki paragraf), `footer` (kulrang fon, markazda kichik matn).

```solution html
<style>
  body { margin: 0; font-family: Arial; }
  header { background: #1e3a8a; color: white; text-align: center; padding: 16px; }
  main { padding: 16px; }
  footer { background: #e2e8f0; text-align: center; padding: 10px; font-size: 13px; }
</style>
<header><h1>Mening saytim</h1></header>
<main>
  <p>Birinchi paragraf.</p>
  <p>Ikkinchi paragraf.</p>
</main>
<footer>© 2026</footer>
```

### 2. Uch teng ustun · Oson

Flex bilan uchta teng ustun yasang (orasida 10px), har birida sarlavha va qisqa matn, har xil och fon.

```solution html
<style>
  .qator { display: flex; gap: 10px; }
  .ustun { flex: 1; padding: 12px; border-radius: 8px; }
</style>
<div class="qator">
  <div class="ustun" style="background: #dbeafe;"><h3>HTML</h3><p>Sahifa tuzilishi</p></div>
  <div class="ustun" style="background: #dcfce7;"><h3>CSS</h3><p>Sahifa ko'rinishi</p></div>
  <div class="ustun" style="background: #fef3c7;"><h3>Python</h3><p>Dasturlash</p></div>
</div>
```

### 3. Yon panelli maket · O'rtacha

Ikki ustunli maket: chapda 200px qat'iy yon panel (menyu), o'ngda qolgan joyni egallaydigan kontent. 600px dan tor ekranda yon panel kontent ustida, to'liq kenglikda tursin.

```solution html
<style>
  * { box-sizing: border-box; }
  .maket { display: flex; gap: 12px; }
  aside { flex: 0 0 200px; background: #f1f5f9; padding: 12px; }
  main { flex: 1; padding: 12px; border: 1px solid #e2e8f0; }
  @media (max-width: 600px) { .maket { flex-direction: column; } aside { flex-basis: auto; } }
</style>
<div class="maket">
  <aside>Menyu</aside>
  <main>Asosiy kontent</main>
</div>
```

### 4. Uch ustunli maket · O'rtacha

Chap panel (1), kontent (2), o'ng panel (1) nisbatidagi uch ustunli maket yasang. Ustunlar orasida 12px, tor ekranda (640px dan kam) hammasi ustma-ust, kontent birinchi o'rinda tursin (`order: -1`).

```solution html
<style>
  * { box-sizing: border-box; }
  .uch { display: flex; gap: 12px; font-family: Arial; }
  .uch > * { padding: 12px; border-radius: 8px; }
  .chap, .ong { flex: 1; background: #f1f5f9; }
  .orta { flex: 2; background: #e0f2fe; }
  @media (max-width: 640px) {
    .uch { flex-direction: column; }
    .orta { order: -1; }
  }
</style>
<div class="uch">
  <aside class="chap">Kategoriyalar</aside>
  <main class="orta">Asosiy kontent</main>
  <aside class="ong">Reklama</aside>
</div>
```

### 5. To'liq sayt skeleti · Qiyin

To'liq maket yasang: `header` (chapda logotip, o'ngda menyu — flex, `justify-content: space-between`), `main` (max 900px, markazda) ichida 3 ta karta (flex, sig'masa keyingi qatorga — `flex: 1 1 200px`), `footer`. Butun sahifa kamida 100vh balandlikda, pastki qism doim pastda. Tor ekranda sarlavhadagi logotip va menyu ustma-ust.

```solution html
<style>
  * { box-sizing: border-box; }
  body { margin: 0; font-family: Arial; }
  .sahifa { display: flex; flex-direction: column; min-height: 100vh; }
  header { display: flex; justify-content: space-between; align-items: center; padding: 12px 18px; background: #0f172a; color: white; }
  header nav a { color: #cbd5e1; text-decoration: none; margin-left: 14px; }
  main { flex: 1; width: 100%; max-width: 900px; margin: 0 auto; padding: 18px; }
  .kartalar { display: flex; flex-wrap: wrap; gap: 12px; }
  .karta { flex: 1 1 200px; padding: 14px; border: 1px solid #e2e8f0; border-radius: 10px; }
  footer { background: #f1f5f9; text-align: center; padding: 12px; color: #475569; }
  @media (max-width: 500px) {
    header { flex-direction: column; gap: 8px; }
    header nav a { margin: 0 7px; }
  }
</style>
<div class="sahifa">
  <header>
    <strong>Bilimdon</strong>
    <nav><a href="#">Darslar</a><a href="#">Testlar</a><a href="#">Aloqa</a></nav>
  </header>
  <main>
    <h2>Kurslar</h2>
    <div class="kartalar">
      <div class="karta">HTML</div>
      <div class="karta">CSS</div>
      <div class="karta">Python</div>
    </div>
  </main>
  <footer>© 2026 Bilimdon</footer>
</div>
```
