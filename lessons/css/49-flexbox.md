---
title: Flexbox — konteyner xususiyatlari
part: flex-grid
summary: Flexbox nima; flex konteyner va flex elementlar; asosiy o'q va ko'ndalang o'q; display: flex va inline-flex; flex-direction (row, column, reverse); flex-wrap; flex-flow; justify-content (flex-start, center, flex-end, space-between, space-around, space-evenly); align-items (stretch, center, flex-start, flex-end, baseline); align-content; gap; to'liq markazlash
minutes: 30
w3s: css3_flexbox css3_flexbox_container css3_flexbox_container_justify css3_flexbox_container_align
---

Flexbox (moslashuvchan quti) — elementlarni bir qatorga yoki bir ustunga terish uchun yaratilgan maket tizimi. U bilan elementlarni yonma-yon qo'yish, orasidagi joyni teng taqsimlash, gorizontal va vertikal markazlash bitta-ikkita qator bilan bajariladi. Oldingi darslarda flex'dan ko'p foydalandik; endi uni tizimli o'rganamiz. Bu darsda **konteyner** (ota-element) xususiyatlari, keyingisida **elementlar** (bolalar) xususiyatlari.

## Qoidalar

1. Ota-elementga `display: flex;` berilsa, u **flex konteyner**, uning to'g'ridan-to'g'ri bolalari esa **flex elementlar** bo'ladi. `inline-flex` — konteyner o'zi inline bo'ladi.
2. Ikki o'q bor: **asosiy o'q** (`flex-direction` yo'nalishi, standart — gorizontal) va **ko'ndalang o'q** (unga perpendikulyar).
3. `flex-direction`: `row` (standart, chapdan o'ngga), `row-reverse`, `column` (tepadan pastga), `column-reverse`.
4. `flex-wrap: wrap;` — sig'magan elementlar keyingi qatorga o'tadi (standart `nowrap` — hammasi bitta qatorda qisiladi). Qisqa yozuv: `flex-flow: row wrap;`.
5. `justify-content` — **asosiy o'q** bo'yicha joylashuv: `flex-start`, `center`, `flex-end`, `space-between`, `space-around`, `space-evenly`.
6. `align-items` — **ko'ndalang o'q** bo'yicha joylashuv: `stretch` (standart — balandlikni to'ldiradi), `center`, `flex-start`, `flex-end`, `baseline`. `align-content` — bir necha qator bo'lganda qatorlarning o'zini joylashtiradi.
7. `gap: 10px;` — elementlar orasidagi masofa (`row-gap`, `column-gap` alohida ham). To'liq markazlash: `display: flex; justify-content: center; align-items: center;`.

## Konteyner va yo'nalish

```html
<style>
  .k { display: flex; gap: 6px; padding: 6px; margin-bottom: 10px; background: #f1f5f9; border: 1px dashed #94a3b8; font: 13px Arial; }
  .k div { padding: 10px 14px; background: #3b82f6; color: white; border-radius: 6px; }
  .k p { margin: 0 8px 0 0; align-self: center; color: #475569; width: 110px; }
</style>
<div class="k"><p>row</p><div>1</div><div>2</div><div>3</div></div>
<div class="k" style="flex-direction: row-reverse;"><p>row-reverse</p><div>1</div><div>2</div><div>3</div></div>
<div class="k" style="flex-direction: column; align-items: flex-start;"><p>column</p><div>1</div><div>2</div><div>3</div></div>
<div class="k" style="display: inline-flex;"><p>inline-flex</p><div>1</div><div>2</div></div> ← konteyner matn bilan bir qatorda
```

* `row` — elementlar chapdan o'ngga; `row-reverse` — o'ngdan chapga, tartib teskari (yorliq ham o'ngga o'tdi, chunki u ham flex element);
* `column` — tepadan pastga: endi asosiy o'q vertikal;
* `inline-flex` — konteyner kengligi kontentga teng va yonida matn turishi mumkin.

## justify-content

```html
<style>
  .j { display: flex; padding: 6px; margin-bottom: 6px; background: #f1f5f9; border: 1px dashed #94a3b8; font: 12px Arial; position: relative; }
  .j div { width: 46px; padding: 8px 0; text-align: center; background: #22c55e; color: white; border-radius: 6px; }
  .j span { position: absolute; right: 8px; top: 12px; color: #64748b; }
</style>
<div class="j" style="justify-content: flex-start;"><div>1</div><div>2</div><div>3</div><span>flex-start</span></div>
<div class="j" style="justify-content: center;"><div>1</div><div>2</div><div>3</div><span>center</span></div>
<div class="j" style="justify-content: flex-end;"><div>1</div><div>2</div><div>3</div><span style="left: 8px; right: auto;">flex-end</span></div>
<div class="j" style="justify-content: space-between;"><div>1</div><div>2</div><div>3</div></div>
<div class="j" style="justify-content: space-around;"><div>1</div><div>2</div><div>3</div></div>
<div class="j" style="justify-content: space-evenly;"><div>1</div><div>2</div><div>3</div></div>
```

| Qiymat | Natija |
|---|---|
| `flex-start` | boshida (chapda) |
| `center` | markazda |
| `flex-end` | oxirida (o'ngda) |
| `space-between` | chetlar devorga tegadi, oraliqlar teng |
| `space-around` | har element atrofida teng joy (chetlarda yarim) |
| `space-evenly` | hamma oraliqlar, chetlar bilan birga, teng |

(Pastki uchtasi — 4-, 5-, 6-qatorlar.) `flex-direction: column` bo'lsa, `justify-content` vertikal ishlaydi.

## align-items va align-content

```html
<style>
  .a { display: inline-flex; gap: 4px; width: 150px; height: 110px; margin: 4px; padding: 4px; vertical-align: top; background: #f1f5f9; border: 1px dashed #94a3b8; font: 11px Arial; }
  .a div { padding: 4px 8px; background: #f97316; color: white; border-radius: 4px; }
  .a .b { font-size: 20px; }
  .a div:nth-child(2) { padding-top: 16px; }
</style>
<div class="a" style="align-items: stretch;"><div>stretch</div><div>2</div><div class="b">3</div></div>
<div class="a" style="align-items: flex-start;"><div>start</div><div>2</div><div class="b">3</div></div>
<div class="a" style="align-items: center;"><div>center</div><div>2</div><div class="b">3</div></div>
<div class="a" style="align-items: flex-end;"><div>end</div><div>2</div><div class="b">3</div></div>
<div class="a" style="align-items: baseline;"><div>base</div><div>2</div><div class="b">3</div></div>
```

* `stretch` — hamma elementlar konteyner balandligini to'ldirdi (balandligi berilmagan bo'lsa);
* `center` — vertikal markazda; `flex-start`/`flex-end` — tepada/pastda;
* `baseline` — elementlar matnning asosiy chizig'i bo'yicha tekislandi: har xil padding va shrift o'lchamiga qaramay, matnlar bir chiziqda.

```html
<style>
  .ac { display: inline-flex; flex-wrap: wrap; gap: 4px; width: 170px; height: 150px; margin: 4px; padding: 4px; vertical-align: top; background: #f1f5f9; border: 1px dashed #94a3b8; }
  .ac div { width: 50px; height: 28px; background: #a855f7; border-radius: 4px; }
  .ac p { width: 100%; margin: 0; font: 11px Arial; height: 14px; }
</style>
<div class="ac" style="align-content: flex-start;"><p>flex-start</p><div></div><div></div><div></div><div></div><div></div></div>
<div class="ac" style="align-content: center;"><p>center</p><div></div><div></div><div></div><div></div><div></div></div>
<div class="ac" style="align-content: space-between;"><p>space-between</p><div></div><div></div><div></div><div></div><div></div></div>
```

`align-content` faqat `flex-wrap: wrap` bo'lib, bir necha qator hosil bo'lganda ishlaydi: u qatorlar to'plamini ko'ndalang o'q bo'ylab joylashtiradi.

## wrap, gap va markazlash

```html
<style>
  .w { display: flex; flex-wrap: wrap; gap: 8px 12px; padding: 8px; margin-bottom: 10px; background: #f1f5f9; font: 13px Arial; }
  .w span { padding: 6px 12px; border-radius: 999px; background: #e0e7ff; color: #3730a3; }
  .markaz { display: flex; justify-content: center; align-items: center; height: 140px; background: #0f172a; border-radius: 10px; }
  .markaz div { padding: 14px 20px; background: white; border-radius: 8px; font: 15px Arial; }
</style>
<div class="w">
  <span>HTML</span><span>CSS</span><span>Flexbox</span><span>Grid</span><span>Animatsiya</span><span>Media query</span><span>Python</span><span>PCEP</span>
</div>
<div class="markaz"><div>Men aniq markazdaman</div></div>
```

* `flex-wrap: wrap` — teglar sig'maganda keyingi qatorga o'tdi; oynani toraytirib ko'ring;
* `gap: 8px 12px` — qatorlar orasida 8px, ustunlar orasida 12px;
* uch qator bilan to'liq markazlash — flexbox'ning eng mashhur qo'llanishi.

## Nima qilish kerak

1. Elementlarni yonma-yon qo'yish kerak bo'lsa, `float` yoki `inline-block` o'rniga flexbox ishlating.
2. Avval qaysi o'q asosiy ekanini aniqlang: `row` da `justify-content` — gorizontal, `column` da — vertikal.
3. Elementlar orasidagi masofa uchun `margin` emas, `gap` ishlating.
4. Teglar, kartalar kabi ko'p elementli qatorlarga `flex-wrap: wrap` qo'shing.
5. Brauzerda **F12** → Elements'da konteyner yonidagi `flex` belgisini bosing — o'qlar va oraliqlar chizilib ko'rinadi.

## O'zingizni tekshiring

```quiz
? Flex konteyner qaysi elementlarga ta'sir qiladi?
- Barcha avlodlariga (nevaralari ham)
+ Faqat to'g'ridan-to'g'ri bolalariga
- Faqat o'ziga
- Qo'shni elementlarga

? `flex-direction: row;` da `justify-content` qaysi yo'nalishda ishlaydi?
+ Gorizontal
- Vertikal
- Diagonal
- Ikkala yo'nalishda

? Chetki elementlar devorga tegib, qolgan oraliqlar teng bo'lishi uchun?
- `space-around`
+ `space-between`
- `space-evenly`
- `center`

? Elementni gorizontal va vertikal markazlash uchun konteynerga nima yoziladi?
- `text-align: center; vertical-align: middle;`
+ `display: flex; justify-content: center; align-items: center;`
- `margin: auto;` ning o'zi
- `align-content: center;` ning o'zi

? Sig'magan flex elementlar keyingi qatorga o'tishi uchun?
- `flex-direction: column;`
+ `flex-wrap: wrap;`
- `overflow: auto;`
- `align-content: wrap;`

? `align-content` qachon ta'sir qiladi?
- Har doim
+ Elementlar bir necha qatorga o'ralganda
- Faqat `column` yo'nalishida
- Faqat bitta element bo'lganda
```

## Topshiriqlar

### 1. Menyu qatori · Oson

To'rtta havolani flex bilan bir qatorga qo'ying, orasida 12px masofa, hammasi markazda (`justify-content: center`).

```solution html
<style>
  nav { display: flex; justify-content: center; gap: 12px; padding: 10px; background: #1e293b; }
  nav a { color: white; text-decoration: none; font-family: Arial; }
</style>
<nav><a href="#">Bosh sahifa</a><a href="#">Darslar</a><a href="#">Testlar</a><a href="#">Aloqa</a></nav>
```

### 2. Markazdagi xabar · Oson

Balandligi 200px blokning o'rtasida (gorizontal va vertikal) «Yuklanmoqda...» yozuvi tursin. Flexbox ishlating.

```solution html
<style>
  .blok { display: flex; justify-content: center; align-items: center; height: 200px; background: #f1f5f9; border-radius: 10px; font-family: Arial; }
</style>
<div class="blok">Yuklanmoqda...</div>
```

### 3. Sarlavha paneli · O'rtacha

Sarlavha paneli yasang: chapda logotip, o'ngda ikki tugma (`justify-content: space-between`), hammasi vertikal markazda (`align-items: center`). Tugmalar o'zaro 8px masofada (ichki flex va `gap`).

```solution html
<style>
  header { display: flex; justify-content: space-between; align-items: center; padding: 12px 16px; background: white; border-bottom: 1px solid #e2e8f0; font-family: Arial; }
  .logo { font-size: 22px; font-weight: bold; color: #2563eb; }
  .tugmalar { display: flex; gap: 8px; }
  .tugmalar button { padding: 6px 14px; border: 1px solid #2563eb; border-radius: 6px; background: white; color: #2563eb; }
  .tugmalar .asosiy { background: #2563eb; color: white; }
</style>
<header>
  <span class="logo">Bilimdon</span>
  <div class="tugmalar"><button type="button">Kirish</button><button class="asosiy" type="button">Ro'yxatdan o'tish</button></div>
</header>
```

### 4. O'raluvchi teglar · O'rtacha

O'nta kapsula shaklidagi tegni 260px kenglikdagi konteynerga joylang: `flex-wrap: wrap`, qatorlar orasida 6px, teglar orasida 8px (`gap`), qatorlar markazda (`justify-content: center`).

```solution html
<style>
  .teglar { display: flex; flex-wrap: wrap; justify-content: center; gap: 6px 8px; width: 260px; padding: 10px; border: 1px solid #e2e8f0; border-radius: 8px; }
  .teglar span { padding: 4px 12px; border-radius: 999px; background: #dcfce7; color: #166534; font: 13px Arial; }
</style>
<div class="teglar">
  <span>html</span><span>css</span><span>flex</span><span>grid</span><span>python</span>
  <span>js</span><span>dizayn</span><span>animatsiya</span><span>test</span><span>maktab</span>
</div>
```

### 5. Narxlar jadvali · Qiyin

Uchta tarif kartasi yasang (flex qator, `gap: 16px`, `justify-content: center`, `align-items: stretch` — kartalar bir xil balandlikda). Har karta ichida ham flex (`flex-direction: column`): sarlavha, narx, imkoniyatlar ro'yxati va eng pastda tugma — tugma doim kartaning pastida turishi uchun ro'yxatga `flex-grow: 1` bering (50-darsdan oldindan tanishuv). 640px dan tor oynada kartalar ustma-ust (`flex-direction: column`).

```solution html
<style>
  * { box-sizing: border-box; }
  .tariflar { display: flex; justify-content: center; align-items: stretch; gap: 16px; font-family: Arial; }
  .tarif { display: flex; flex-direction: column; width: 200px; padding: 18px; border: 1px solid #e2e8f0; border-radius: 12px; }
  .tarif h3 { margin: 0; }
  .narx { font-size: 26px; font-weight: bold; margin: 8px 0; }
  .tarif ul { flex-grow: 1; padding-left: 18px; margin: 0 0 14px; }
  .tarif button { padding: 10px; border: none; border-radius: 8px; background: #2563eb; color: white; }
  .tarif.tanlangan { border: 2px solid #2563eb; }
  @media (max-width: 640px) { .tariflar { flex-direction: column; align-items: center; } }
</style>
<div class="tariflar">
  <div class="tarif"><h3>Bepul</h3><p class="narx">0 so'm</p><ul><li>5 ta dars</li></ul><button type="button">Tanlash</button></div>
  <div class="tarif tanlangan"><h3>Standart</h3><p class="narx">49 000</p><ul><li>Barcha darslar</li><li>Testlar</li><li>Sertifikat</li></ul><button type="button">Tanlash</button></div>
  <div class="tarif"><h3>Maktab</h3><p class="narx">Kelishiladi</p><ul><li>Butun sinf</li><li>O'qituvchi paneli</li></ul><button type="button">Bog'lanish</button></div>
</div>
```
