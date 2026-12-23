---
title: Blok va qator elementlar, div
part: tuzilma
summary: Blok elementlar butun kenglikni egallaydi, qator elementlar matn ichida turadi; span; div — konteyner; div'larni yonma-yon qo'yish — float, inline-block, flex, grid; markazlash
minutes: 25
w3s: html_blocks html_div
---

Har bir HTML elementning ko'rinish turi bor: **blok** yoki **qator** (inline). Bu turi element yangi qatordan boshlanishini yoki matn ichida turishini belgilaydi. `<div>` esa boshqa elementlarni guruhlab, bitta blokka yig'adi.

## Qoidalar

1. Blok element doim yangi qatordan boshlanadi va butun kenglikni egallaydi: `<div>`, `<p>`, `<h1>`–`<h6>`, `<ul>`, `<ol>`, `<li>`, `<table>`, `<form>`.
2. Qator element yangi qatordan boshlanmaydi va faqat kerakli kenglikni egallaydi: `<span>`, `<a>`, `<b>`, `<strong>`, `<em>`, `<img>`, `<code>`.
3. Qator element ichiga blok element qo'yilmaydi: `<span><p>...</p></span>` — noto'g'ri.
4. `<div>` — blok konteyner, `<span>` — qator konteyner. Ikkalasining ham o'z ma'nosi yo'q: ular CSS uslub berish yoki guruhlash uchun.
5. Blokni markazga qo'yish: unga kenglik berib, `margin: auto` yozish.
6. Bir nechta `<div>` ni yonma-yon qo'yishning to'rt usuli bor: `float`, `display: inline-block`, `display: flex`, `display: grid`. Hozir eng ko'p `flex` va `grid` ishlatiladi.

## Blok va qator elementlar

```html
<div style="border: 1px solid red;">Bu div — blok element, butun kenglikni egallaydi.</div>
<p style="border: 1px solid blue;">Bu paragraf ham blok.</p>
<p>Bu paragraf ichida <span style="border: 1px solid green;">span — qator element</span> bor, u matn ichida turibdi.</p>
<p>Havola ham qator element: <a href="#">havola</a> va <b>qalin matn</b> ham.</p>
```

Chegaralar ko'rsatib turibdi: blok elementlar ekranning bir chetidan ikkinchi chetigacha cho'zilgan, qator elementlar faqat o'z matni kengligida.

## span

`<span>` matnning bir qismiga uslub berish uchun:

```html
<p>Mening ko'zlarim <span style="color: blue; font-weight: bold;">ko'k</span>, sochlarim <span style="color: brown; font-weight: bold;">jigarrang</span>.</p>
```

## div — konteyner

`<div>` bir nechta elementni bitta guruhga yig'adi. Guruhga birdaniga uslub berish mumkin:

```html
<div style="background-color: #0f766e; color: white; padding: 20px;">
  <h2>Toshkent</h2>
  <p>Toshkent — O'zbekistonning poytaxti va eng katta shahri.</p>
  <p>Aholisi 3 milliondan ortiq.</p>
</div>
```

Bu yerda uchta element (`h2` va ikkita `p`) bitta div ichida — fon va padding hammasiga birga qo'llandi.

### div'ni markazga qo'yish

Div kengligini bering va `margin: auto` yozing — chap va o'ng tashqi bo'shliqlar teng bo'ladi:

```html
<div style="width: 60%; margin: auto; border: 2px solid #2563eb; padding: 10px;">
  <p>Bu div sahifaning markazida.</p>
</div>
```

## div'larni yonma-yon qo'yish

Div blok element bo'lgani uchun har biri yangi qatordan boshlanadi. Ularni bir qatorga qo'yishning to'rt usuli:

**1. float** — eski usul, hali ham uchraydi:

```html
<style>
  .float-quti { float: left; width: 33%; background-color: #fde68a; padding: 10px; box-sizing: border-box; }
</style>
<div class="float-quti">Toshkent</div>
<div class="float-quti">Samarqand</div>
<div class="float-quti">Buxoro</div>
```

**2. inline-block** — div qator element kabi tiziladi, lekin kenglik va balandlik olishi mumkin:

```html
<style>
  .ib-quti { display: inline-block; width: 30%; background-color: #bfdbfe; padding: 10px; }
</style>
<div class="ib-quti">Toshkent</div>
<div class="ib-quti">Samarqand</div>
<div class="ib-quti">Buxoro</div>
```

**3. flex** — ota elementga `display: flex` yoziladi, ichidagi div'lar o'zi bir qatorga tiziladi:

```html
<style>
  .flex-ota { display: flex; gap: 10px; }
  .flex-ota div { background-color: #bbf7d0; padding: 10px; flex: 1; }
</style>
<div class="flex-ota">
  <div>Toshkent</div>
  <div>Samarqand</div>
  <div>Buxoro</div>
</div>
```

**4. grid** — ota elementga `display: grid` va ustunlar soni beriladi:

```html
<style>
  .grid-ota { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 10px; }
  .grid-ota div { background-color: #fbcfe8; padding: 10px; }
</style>
<div class="grid-ota">
  <div>Toshkent</div>
  <div>Samarqand</div>
  <div>Buxoro</div>
</div>
```

* `gap` — elementlar orasidagi bo'shliq;
* `flex: 1` — hamma elementlar bo'sh joyni teng bo'lib oladi;
* `1fr 1fr 1fr` — uchta teng ustun.

Flex va Grid CSS kursida batafsil o'rganiladi.

## Nima qilish kerak

1. Saytingizdagi har bir bo'limni (masalan, «Men haqimda», «Qiziqishlarim») alohida `<div>` ga oling.
2. Har bir div'ga fon rangi va padding bering.
3. Paragraf ichidagi muhim so'zni `<span>` bilan rangli qiling.
4. Asosiy kontentni `width: 80%; margin: auto` bilan markazga qo'ying.
5. Uchta kartochkani `display: flex` bilan yonma-yon qo'ying.

## O'zingizni tekshiring

```quiz
? Qaysi biri blok element?
+ `<div>`
- `<span>`
- `<a>`
- `<b>`

? Qator element qanday ko'rinadi?
- Har doim yangi qatordan boshlanadi
+ Matn ichida turadi va faqat kerakli kenglikni egallaydi
- Butun ekranni egallaydi
- Faqat rasm bo'lishi mumkin

? Matnning bir qismiga uslub berish uchun qaysi teg qulay?
- `<div>`
+ `<span>`
- `<p>`
- `<section>`

? Div'ni gorizontal markazga qo'yish uchun?
- `text-align: center;`
+ Kenglik berib, `margin: auto;`
- `float: center;`
- `align: middle;`

? Div'lar bir qatorga tizilishi uchun ota elementga nima yoziladi?
- `display: block;`
+ `display: flex;`
- `float: none;`
- `position: static;`

? Qaysi yozuv noto'g'ri?
- `<div><p>Matn</p></div>`
- `<p><span>Matn</span></p>`
+ `<span><p>Matn</p></span>`
- `<div><span>Matn</span></div>`
```

## Topshiriqlar

### 1. Rangli so'zlar · Oson

Paragraf yozing: «Svetoforda qizil, sariq va yashil chiroq bor». Har bir rang nomi `<span>` bilan o'z rangida va qalin bo'lsin.

```solution html
<p>Svetoforda <span style="color: red; font-weight: bold;">qizil</span>, <span style="color: orange; font-weight: bold;">sariq</span> va <span style="color: green; font-weight: bold;">yashil</span> chiroq bor.</p>
```

### 2. Ma'lumot bloki · Oson

`<div>` yasang: ichida `h3` sarlavha va ikkita paragraf. Div foni `#e0f2fe`, chegarasi chapda 5px `#0284c7` (`border-left`), padding 15px.

```solution html
<div style="background-color: #e0f2fe; border-left: 5px solid #0284c7; padding: 15px;">
  <h3>Bilasizmi?</h3>
  <p>Yer Quyosh atrofini 365 kunda aylanib chiqadi.</p>
  <p>Oy Yer atrofini taxminan 27 kunda aylanadi.</p>
</div>
```

### 3. Markazdagi xat · O'rtacha

Xat ko'rinishidagi div yasang: kengligi 70%, markazda, oq fon, 1px kulrang chegara, padding 20px. Ichida murojaat, ikkita paragraf va o'ngga tekislangan imzo.

```solution html
<div style="width: 70%; margin: auto; background-color: white; border: 1px solid gray; padding: 20px;">
  <p>Hurmatli ota-onalar!</p>
  <p>Shanba kuni maktabimizda ochiq eshiklar kuni bo'ladi.</p>
  <p>Sizni kutib qolamiz.</p>
  <p style="text-align: right;">Maktab ma'muriyati</p>
</div>
```

### 4. Uchta kartochka · O'rtacha

Uchta kartochkani `display: flex` bilan yonma-yon qo'ying, orasida 15px bo'shliq. Har bir kartochka: `h3` va paragraf, foni `#f1f5f9`, padding 15px, kenglik teng (`flex: 1`).

```solution html
<style>
  .kartalar { display: flex; gap: 15px; }
  .karta { flex: 1; background-color: #f1f5f9; padding: 15px; }
</style>
<div class="kartalar">
  <div class="karta"><h3>HTML</h3><p>Sahifa tuzilishi.</p></div>
  <div class="karta"><h3>CSS</h3><p>Sahifa ko'rinishi.</p></div>
  <div class="karta"><h3>JavaScript</h3><p>Sahifa harakati.</p></div>
</div>
```

### 5. To'rt usul · Qiyin

Bir xil ikkita div'ni to'rt xil usulda yonma-yon qo'ying: `float`, `inline-block`, `flex` va `grid`. Har bir usul oldidan `h4` sarlavha uning nomini yozsin. Div'lar foni har xil bo'lsin. `float` misolidan keyin `<div style="clear: both;"></div>` qo'ying — keyingi sarlavha float'lar ostiga tushishi uchun.

```solution html
<style>
  .q { padding: 10px; background-color: #fde68a; }
  .q2 { background-color: #a7f3d0; }
</style>
<h4>float</h4>
<div class="q" style="float: left; width: 50%; box-sizing: border-box;">Birinchi</div>
<div class="q q2" style="float: left; width: 50%; box-sizing: border-box;">Ikkinchi</div>
<div style="clear: both;"></div>
<h4>inline-block</h4>
<div class="q" style="display: inline-block; width: 45%;">Birinchi</div>
<div class="q q2" style="display: inline-block; width: 45%;">Ikkinchi</div>
<h4>flex</h4>
<div style="display: flex;">
  <div class="q" style="flex: 1;">Birinchi</div>
  <div class="q q2" style="flex: 1;">Ikkinchi</div>
</div>
<h4>grid</h4>
<div style="display: grid; grid-template-columns: 1fr 1fr;">
  <div class="q">Birinchi</div>
  <div class="q q2">Ikkinchi</div>
</div>
```
