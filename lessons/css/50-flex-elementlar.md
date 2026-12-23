---
title: Flex elementlar — order, flex-grow, flex-shrink, flex-basis, align-self
part: flex-grid
summary: Flex element xususiyatlari; order — ko'rinish tartibi; flex-grow — bo'sh joyni bo'lishish; flex-shrink — joy yetmaganda qisqarish; flex-basis — boshlang'ich o'lcham; flex qisqa yozuvi (flex: 1, flex: auto, flex: none, flex: 0 0 200px); align-self; margin-left: auto bilan surish; moslashuvchan flex maketlar
minutes: 30
w3s: css3_flexbox_items css3_flexbox_responsive
---

49-darsda konteyner xususiyatlari bilan elementlarni birdaniga joylashtirgan edik. Endi har bir elementni alohida boshqaramiz: qaysi biri bo'sh joyni ko'proq olsin, qaysi biri qisqarmasin, qaysi biri birinchi tursin yoki boshqalardan farqli tekislansin. Bu xususiyatlar **flex elementlarga** (bolalarga) yoziladi.

## Qoidalar

1. `order: 2;` — element ko'rinish tartibi (standart `0`). Kichik raqam oldinda. HTML tartibi o'zgarmaydi — klaviatura va ekran o'quvchi eski tartibda yuradi, shuning uchun ehtiyot bo'ling.
2. `flex-grow: 1;` — bo'sh joy qolsa, element o'sadi. Bo'sh joy `flex-grow` qiymatlari nisbatida bo'linadi (standart `0` — o'smaydi).
3. `flex-shrink: 0;` — joy yetmasa ham element qisqarmaydi (standart `1` — hamma teng qisqaradi).
4. `flex-basis: 200px;` — o'sish yoki qisqarishdan **oldingi** boshlang'ich o'lcham (standart `auto` — `width` yoki kontent o'lchami).
5. Qisqa yozuv `flex: grow shrink basis;`: `flex: 1` = `1 1 0%` (joyni teng bo'lishadi); `flex: auto` = `1 1 auto`; `flex: none` = `0 0 auto` (o'zgarmaydi); `flex: 0 0 200px` — doim 200px.
6. `align-self` — bitta elementni ko'ndalang o'q bo'ylab boshqalardan farqli tekislaydi (`align-items` ni shu element uchun bekor qiladi).
7. `margin-left: auto;` — element (va undan keyingilari) qatorning oxiriga suriladi: flex'da `auto` margin bo'sh joyning hammasini oladi.

## order

```html
<style>
  .k { display: flex; gap: 6px; padding: 6px; background: #f1f5f9; font: 14px Arial; margin-bottom: 8px; }
  .k div { padding: 10px 16px; background: #3b82f6; color: white; border-radius: 6px; }
</style>
<div class="k"><div>1</div><div>2</div><div>3</div><div>4</div></div>
<div class="k">
  <div style="order: 3;">1 (order 3)</div>
  <div style="order: 1;">2 (order 1)</div>
  <div>3 (order 0)</div>
  <div style="order: -1; background: #dc2626;">4 (order -1)</div>
</div>
```

* ikkinchi qatorda tartib: avval `-1`, keyin `0`, `1`, `3` — HTML'da esa 1, 2, 3, 4;
* `order` ko'pincha media query bilan ishlatiladi: telefonda asosiy kontentni yon paneldan oldinga chiqarish uchun (32-dars).

## flex-grow, flex-shrink, flex-basis

```html
<style>
  .g { display: flex; gap: 6px; padding: 6px; background: #f1f5f9; font: 12px Arial; margin-bottom: 8px; }
  .g div { padding: 10px 6px; background: #22c55e; color: white; border-radius: 6px; text-align: center; }
</style>
<div class="g"><div>grow 0</div><div>grow 0</div><div>grow 0</div></div>
<div class="g"><div style="flex-grow: 1;">grow 1</div><div>grow 0</div><div>grow 0</div></div>
<div class="g"><div style="flex-grow: 1;">grow 1</div><div style="flex-grow: 1;">grow 1</div><div style="flex-grow: 2;">grow 2</div></div>
```

* birinchi qator — hech kim o'smaydi, o'ngda bo'sh joy qoldi;
* ikkinchi qator — bo'sh joyning hammasini birinchi element oldi;
* uchinchi qator — bo'sh joy 1:1:2 nisbatda bo'lindi (diqqat: elementlarning o'zi emas, **qo'shimcha joy** bo'lindi).

```html
<style>
  .s { display: flex; gap: 6px; width: 300px; padding: 6px; background: #f1f5f9; font: 12px Arial; margin-bottom: 8px; }
  .s div { flex-basis: 150px; padding: 10px 4px; background: #f97316; color: white; border-radius: 6px; text-align: center; }
  .s .qat { flex-shrink: 0; background: #7c2d12; }
</style>
<div class="s"><div>150px</div><div>150px</div><div>150px</div></div>
<div class="s"><div class="qat">shrink 0</div><div>150px</div><div>150px</div></div>
```

* uchta 150px li element 300px ga sig'maydi — hammasi teng qisqardi (`flex-shrink: 1`);
* `flex-shrink: 0` li element o'z 150px ini saqladi, qolgan ikkitasi ko'proq qisqardi;
* `flex-basis` — «boshida shuncha bo'lsin, keyin o'sish/qisqarish qoidasi ishlaydi».

## flex qisqa yozuvi va align-self

```html
<style>
  .f { display: flex; gap: 6px; padding: 6px; background: #f1f5f9; font: 12px Arial; margin-bottom: 8px; }
  .f div { padding: 10px 6px; background: #8b5cf6; color: white; border-radius: 6px; text-align: center; }
  .a { display: flex; gap: 6px; height: 110px; padding: 6px; background: #f1f5f9; align-items: flex-start; font: 12px Arial; }
  .a div { padding: 8px 12px; background: #0ea5e9; color: white; border-radius: 6px; }
</style>
<div class="f"><div style="flex: 1;">flex: 1</div><div style="flex: 1;">flex: 1 — juda uzun matn</div><div style="flex: 1;">flex: 1</div></div>
<div class="f"><div style="flex: auto;">flex: auto</div><div style="flex: auto;">flex: auto — juda uzun matn</div><div style="flex: auto;">auto</div></div>
<div class="f"><div style="flex: 0 0 120px;">0 0 120px</div><div style="flex: 1;">flex: 1 — qolgan joy</div><div style="flex: none;">none</div></div>
<div class="a">
  <div>flex-start</div>
  <div style="align-self: center;">center</div>
  <div style="align-self: flex-end;">flex-end</div>
  <div style="align-self: stretch;">stretch</div>
</div>
```

* `flex: 1` — boshlang'ich o'lcham 0, shuning uchun matn uzunligidan qat'i nazar uchala element **teng**;
* `flex: auto` — boshlang'ich o'lcham kontent, uzun matnli element kengroq;
* `flex: 0 0 120px` — qat'iy 120px (yon panel uchun), `flex: none` — kontent kengligida;
* konteynerda `align-items: flex-start`, lekin har element `align-self` bilan o'z joyini tanladi.

### margin: auto bilan surish

```html
<style>
  .m { display: flex; align-items: center; gap: 12px; padding: 10px 14px; background: #1e293b; font: 14px Arial; border-radius: 8px; }
  .m a { color: #e2e8f0; text-decoration: none; }
  .m .logo { font-weight: bold; color: white; }
  .m .kirish { margin-left: auto; padding: 6px 12px; background: #3b82f6; border-radius: 6px; color: white; }
</style>
<nav class="m"><span class="logo">Bilimdon</span><a href="#">Darslar</a><a href="#">Testlar</a><a class="kirish" href="#">Kirish</a></nav>
```

`margin-left: auto` — «Kirish» tugmasi va undan chapdagi bo'sh joyning hammasini oldi, tugma o'ngga surildi. Bu `justify-content` bilan qilib bo'lmaydigan ish: elementlarning bir qismi chapda, bir qismi o'ngda.

## Moslashuvchan flex maket

```html
<style>
  * { box-sizing: border-box; }
  .maket { display: flex; flex-wrap: wrap; gap: 12px; font-family: Arial; }
  .maket > * { padding: 14px; border-radius: 8px; }
  .yon { flex: 1 1 180px; background: #fef3c7; }
  .asosiy { flex: 3 1 300px; background: #e0f2fe; }
  .kartalar { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 12px; }
  .karta { flex: 1 1 140px; padding: 12px; background: white; border-radius: 6px; }
</style>
<div class="maket">
  <aside class="yon">Yon panel (kamida 180px)</aside>
  <main class="asosiy">
    Asosiy qism (kamida 300px, joy 3 baravar ko'p)
    <div class="kartalar"><div class="karta">A</div><div class="karta">B</div><div class="karta">C</div></div>
  </main>
</div>
```

Media query'siz moslashuvchan maket:

* `flex: 1 1 180px` va `flex: 3 1 300px` — keng oynada yonma-yon, bo'sh joy 1:3 bo'linadi;
* oyna 180 + 300 + 12 = 492px dan torayganda `flex-wrap` asosiy qismni keyingi qatorga tushiradi;
* ichki kartalar `flex: 1 1 140px` — sig'ganicha bir qatorda, sig'masa keyingi qatorga o'tadi.

## Nima qilish kerak

1. Teng ustunlar uchun hamma elementga `flex: 1` bering.
2. Yon panel kabi qat'iy o'lchamli qism uchun `flex: 0 0 250px` (yoki `flex-shrink: 0`) ishlating.
3. Bir qismni qatorning oxiriga surish uchun `margin-left: auto` qo'llang.
4. `flex: 1 1 200px` + `flex-wrap: wrap` bilan media query'siz moslashuvchan kartalar yasang.
5. `order` ni faqat ko'rinish uchun ishlating — muhim tartibni HTML'ning o'zida to'g'ri yozing.

## O'zingizni tekshiring

```quiz
? Qaysi element birinchi ko'rinadi: `order: 2`, `order: 0` yoki `order: -1`?
- `order: 2`
- `order: 0`
+ `order: -1`
- HTML'da birinchi yozilgani

? `flex-grow: 2;` li element `flex-grow: 1;` li elementga nisbatan nima oladi?
+ Bo'sh joydan ikki baravar ko'p ulush
- Ikki baravar katta umumiy kenglik
- Ikki baravar kichik joy
- Farqi yo'q

? Element joy yetmaganda ham qisqarmasligi uchun?
- `flex-grow: 0;`
+ `flex-shrink: 0;`
- `flex-basis: 0;`
- `order: 0;`

? `flex: 1;` nimaning qisqa yozuvi?
- `flex-grow: 1;` ning o'zi
+ `flex: 1 1 0%;`
- `flex: 1 0 auto;`
- `flex: 0 0 1px;`

? Bitta elementni boshqalardan farqli vertikal tekislash uchun?
- `align-items`
+ `align-self`
- `justify-self`
- `vertical-align`

? Navigatsiyada oxirgi havolani o'ng chetga surish uchun unga nima beriladi?
- `float: right;`
- `justify-content: flex-end;`
+ `margin-left: auto;`
- `order: 99;`
```

## Topshiriqlar

### 1. Teng uch ustun · Oson

Flex qatorida uchta blok yasang: har biri `flex: 1`, orasida 10px, har xil uzunlikdagi matn bilan — baribir teng kenglikda bo'lsin.

```solution html
<style>
  .qator { display: flex; gap: 10px; }
  .qator div { flex: 1; padding: 12px; background: #e0e7ff; border-radius: 8px; font-family: Arial; }
</style>
<div class="qator">
  <div>Qisqa</div>
  <div>Bu blokda ancha uzunroq matn yozilgan</div>
  <div>O'rtacha matn</div>
</div>
```

### 2. Qidiruv qatori · Oson

Qidiruv qatori yasang: maydon qolgan hamma joyni egallaydi (`flex: 1`), tugma o'z o'lchamida qoladi (`flex: none`), orasida 8px.

```solution html
<style>
  .qidiruv { display: flex; gap: 8px; max-width: 420px; }
  .qidiruv input { flex: 1; padding: 8px 10px; border: 1px solid #cbd5e1; border-radius: 6px; }
  .qidiruv button { flex: none; padding: 8px 16px; border: none; border-radius: 6px; background: #2563eb; color: white; }
</style>
<form class="qidiruv">
  <input type="search" placeholder="Dars qidirish" aria-label="Qidirish">
  <button type="button">Qidirish</button>
</form>
```

### 3. Navigatsiya: chap va o'ng · O'rtacha

Navigatsiya paneli: chapda logotip va uchta havola, o'ngda ikkita tugma. O'ng guruhni `margin-left: auto` bilan suring, hammasi vertikal markazda.

```solution html
<style>
  nav { display: flex; align-items: center; gap: 14px; padding: 10px 16px; background: #0f172a; font-family: Arial; }
  nav a { color: #cbd5e1; text-decoration: none; }
  .logo { color: white; font-weight: bold; }
  .ong { margin-left: auto; display: flex; gap: 8px; }
  .ong button { padding: 6px 12px; border: 1px solid #475569; border-radius: 6px; background: transparent; color: white; }
</style>
<nav>
  <span class="logo">Bilimdon</span>
  <a href="#">Darslar</a><a href="#">Testlar</a><a href="#">Natijalar</a>
  <div class="ong"><button type="button">Kirish</button><button type="button">Ro'yxat</button></div>
</nav>
```

### 4. Mobil tartib · O'rtacha

Uch qismli maket: yon panel (`flex: 0 0 160px`), kontent (`flex: 1`), reklama (`flex: 0 0 120px`). 600px dan tor oynada `flex-direction: column` bo'lsin va kontent `order: -1` bilan birinchi chiqsin.

```solution html
<style>
  .maket { display: flex; gap: 10px; font-family: Arial; }
  .maket > * { padding: 12px; border-radius: 8px; }
  .yon { flex: 0 0 160px; background: #fef3c7; }
  .kontent { flex: 1; background: #e0f2fe; }
  .reklama { flex: 0 0 120px; background: #fce7f3; }
  @media (max-width: 600px) {
    .maket { flex-direction: column; }
    .maket > * { flex-basis: auto; }
    .kontent { order: -1; }
  }
</style>
<div class="maket">
  <aside class="yon">Menyu</aside>
  <main class="kontent">Asosiy kontent</main>
  <aside class="reklama">Reklama</aside>
</div>
```

### 5. Media query'siz moslashuvchan galereya · Qiyin

Sakkizta rasm kartasidan galereya yasang: konteyner `display: flex; flex-wrap: wrap; gap: 12px`, har karta `flex: 1 1 160px` va `max-width: 260px` (oxirgi qatordagi kartalar haddan tashqari cho'zilmasin). Kartada rasm (`object-fit: cover`, balandligi 110px) va ostida sarlavha. Kartalardan biri — «tanlangan» — `flex-grow: 2` bilan boshqalardan kengroq bo'lsin va `order: -1` bilan birinchi tursin.

```solution html
<style>
  * { box-sizing: border-box; }
  .galereya { display: flex; flex-wrap: wrap; gap: 12px; font-family: Arial; }
  .karta { flex: 1 1 160px; max-width: 260px; border: 1px solid #e2e8f0; border-radius: 10px; overflow: hidden; }
  .karta img { display: block; width: 100%; height: 110px; object-fit: cover; }
  .karta p { margin: 0; padding: 8px 10px; font-size: 14px; }
  .karta.tanlangan { flex-grow: 2; max-width: 540px; order: -1; border-color: #2563eb; }
</style>
<div class="galereya">
  <div class="karta"><img src="/static/img/frontend/manzara.svg" alt="Manzara 1"><p>Tog'</p></div>
  <div class="karta"><img src="/static/img/frontend/olma.svg" alt="Olma"><p>Olma</p></div>
  <div class="karta"><img src="/static/img/frontend/mushuk.svg" alt="Mushuk"><p>Mushuk</p></div>
  <div class="karta tanlangan"><img src="/static/img/frontend/manzara.svg" alt="Tanlangan manzara"><p>Haftaning surati</p></div>
  <div class="karta"><img src="/static/img/frontend/avatar.svg" alt="Avatar"><p>Profil</p></div>
  <div class="karta"><img src="/static/img/frontend/manzara.svg" alt="Manzara 2"><p>Vodiy</p></div>
  <div class="karta"><img src="/static/img/frontend/olma.svg" alt="Olma 2"><p>Bog'</p></div>
  <div class="karta"><img src="/static/img/frontend/mushuk.svg" alt="Mushuk 2"><p>Uy hayvoni</p></div>
</div>
```
