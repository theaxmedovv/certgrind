---
title: Media query — ekranga qarab uslub berish
part: advanced
summary: @media qoidasi va media turlari (screen, print, all); min-width va max-width shartlari; and, vergul (yoki), not; oraliq sintaksisi (width >= 600px); orientation, hover, prefers-color-scheme, prefers-reduced-motion; to'xtash nuqtalari (breakpoint) va mobile-first yondashuv; menyu va ustunlarni moslash; chop etish uchun uslub
minutes: 30
w3s: css3_mediaqueries css3_mediaqueries_ex
---

Sayt telefonda ham, planshetda ham, katta monitorda ham ochiladi. Bitta maket hammasiga to'g'ri kelmaydi: kompyuterda uch ustun qulay, telefonda esa ular sig'maydi. **Media query** — «agar ekran shunday bo'lsa, bu qoidalarni qo'lla» degan shart. U bilan bir sahifa har xil qurilmada har xil ko'rinadi.

## Qoidalar

1. Yozilishi: `@media shart { qoidalar }`. Masalan, `@media (max-width: 600px) { .menyu { flex-direction: column; } }`.
2. `max-width: 600px` — ekran **600px yoki undan tor** bo'lsa; `min-width: 600px` — **600px yoki undan keng** bo'lsa. Zamonaviy yozuv: `(width <= 600px)`, `(width >= 600px)`, `(600px <= width <= 900px)`.
3. Bir nechta shart: `and` — ikkalasi ham bajarilsin: `(min-width: 600px) and (max-width: 900px)`; vergul — biri bajarilsa yetarli; `not` — shartni teskari qiladi.
4. Media turlari: `screen` (ekran), `print` (chop etish), `all` (hammasi, standart). `@media print { ... }` — sahifa qog'ozga chiqarilganda.
5. Boshqa xususiyatlar: `orientation: portrait | landscape`, `hover: hover` (sichqonchali qurilma), `prefers-color-scheme: dark` (tizimda qorong'i rejim), `prefers-reduced-motion: reduce`.
6. **Mobile-first**: avval telefon uchun oddiy uslub yoziladi, keyin `min-width` bilan katta ekranlar uchun qo'shimchalar. Bunda kod qisqaroq va telefon ortiqcha qoidalarni yuklamaydi.
7. Media query ichidagi qoidalar oddiy kaskad qoidasiga bo'ysunadi: ular asosiy qoidalardan **keyin** yozilishi kerak, aks holda asosiy qoida ularni bosib ketadi.

## min-width va max-width

Natija oynasining kengligini o'zgartirib ko'ring:

```html
<style>
  .holat { padding: 14px; border-radius: 8px; font: bold 16px Arial; color: white; background: #64748b; }
  .holat::after { content: "Standart"; }
  @media (max-width: 500px) { .holat { background: #dc2626; } .holat::after { content: "500px va tor — telefon"; } }
  @media (min-width: 501px) and (max-width: 800px) { .holat { background: #f59e0b; } .holat::after { content: "501–800px — planshet"; } }
  @media (min-width: 801px) { .holat { background: #16a34a; } .holat::after { content: "801px va keng — kompyuter"; } }
</style>
<div class="holat"></div>
```

* uchta shart oraliqlari bir-biriga tegmaydi: 500 / 501 / 801 — har qanday kenglikda faqat bittasi ishlaydi;
* `and` bilan ikki shart birlashtirildi: ham 501px dan keng, ham 800px dan tor;
* bir xil yozuv zamonaviy sintaksisda: `@media (501px <= width <= 800px)`.

## Mobile-first maket

```html
<style>
  * { box-sizing: border-box; }
  .kartalar { display: grid; grid-template-columns: 1fr; gap: 10px; font-family: Arial; }
  .k { padding: 16px; border-radius: 8px; background: #e0e7ff; }
  .menyu { display: flex; flex-direction: column; gap: 4px; margin-bottom: 10px; font-family: Arial; }
  .menyu a { padding: 8px 12px; background: #1e293b; color: white; text-decoration: none; border-radius: 6px; }
  @media (min-width: 520px) {
    .kartalar { grid-template-columns: 1fr 1fr; }
    .menyu { flex-direction: row; }
  }
  @media (min-width: 800px) {
    .kartalar { grid-template-columns: repeat(4, 1fr); }
  }
</style>
<nav class="menyu"><a href="#">Bosh sahifa</a><a href="#">Darslar</a><a href="#">Aloqa</a></nav>
<div class="kartalar">
  <div class="k">1</div><div class="k">2</div><div class="k">3</div><div class="k">4</div>
</div>
```

1. Avval telefon uchun: bitta ustun (`grid-template-columns: 1fr`), menyu ustma-ust;
2. `min-width: 520px` — menyu qatorga o'tadi, kartalar 2 ustunda;
3. `min-width: 800px` — kartalar 4 ustunda.

Har bir keyingi media query faqat **o'zgaradigan** narsani yozadi, qolgani meros bo'lib keladi. (Grid 51–53-darslarda batafsil.)

### Ommabop to'xtash nuqtalari

| Nom | Shart (mobile-first) | Qurilmalar |
|---|---|---|
| Kichik | standart (media query'siz) | telefonlar |
| O'rta | `min-width: 600px` | katta telefonlar, kichik planshetlar |
| Katta | `min-width: 900px` | planshetlar, noutbuklar |
| Juda katta | `min-width: 1200px` | katta monitorlar |

To'xtash nuqtalarini qurilmalarga emas, **kontentga** qarab tanlang: maket qayerda buzila boshlasa, o'sha yerga media query qo'ying.

## Boshqa media xususiyatlar

```html
<style>
  .x { padding: 10px; margin: 6px 0; border-radius: 8px; font: 14px Arial; background: #f1f5f9; }
  .yonalish::after { content: "Oyna tik (portrait)"; }
  @media (orientation: landscape) { .yonalish::after { content: "Oyna yotiq (landscape)"; } }
  .sichqon::after { content: "Sensorli ekran: hover yo'q"; }
  @media (hover: hover) { .sichqon::after { content: "Sichqonchali qurilma: hover bor"; } }
  .mavzu { background: #ffffff; color: #0f172a; border: 1px solid #e2e8f0; }
  .mavzu::after { content: "Tizimda yorug' rejim"; }
  @media (prefers-color-scheme: dark) { .mavzu { background: #0f172a; color: #e2e8f0; } .mavzu::after { content: "Tizimda qorong'i rejim"; } }
  .harakat { animation: tebran 1s ease-in-out infinite alternate; }
  .harakat::after { content: "Animatsiya yoqiq"; }
  @keyframes tebran { to { transform: translateX(20px); } }
  @media (prefers-reduced-motion: reduce) { .harakat { animation: none; } .harakat::after { content: "Harakat kamaytirilgan — animatsiya o'chiq"; } }
</style>
<div class="x yonalish"></div>
<div class="x sichqon"></div>
<div class="x mavzu"></div>
<div class="x harakat"></div>
```

* `orientation` — oyna eni bo'yidan katta bo'lsa `landscape`;
* `hover: hover` — hover effektlarini faqat sichqonchali qurilmalarda ko'rsatish uchun;
* `prefers-color-scheme` va `prefers-reduced-motion` — foydalanuvchining tizim sozlamalari (47- va 31-darslar).

## Chop etish uchun uslub

```css
@media print {
  nav, footer, .reklama, button { display: none; }   /* qog'ozda keraksiz qismlar */
  body { color: black; background: white; font-size: 12pt; }
  a::after { content: " (" attr(href) ")"; }         /* havola manzilini ko'rsatish */
  h2 { break-after: avoid; }                          /* sarlavha sahifa oxirida yolg'iz qolmasin */
}
```

Brauzerda **Ctrl + P** bosing — chop etish oynasida sahifa shu qoidalar bilan ko'rinadi.

## Nima qilish kerak

1. Sahifa `<head>` ida `<meta name="viewport" content="width=device-width, initial-scale=1">` borligini tekshiring — busiz telefonda media query to'g'ri ishlamaydi (54-dars).
2. Mobile-first yondashing: avval telefon uslubi, keyin `min-width` bilan kattaroq ekranlar.
3. Media query'larni asosiy qoidalardan keyin yozing.
4. Natija oynasi yoki brauzerdagi **F12** → qurilma rejimi (Ctrl + Shift + M) bilan har xil kengliklarni sinang.
5. Chop etiladigan sahifalarga (masalan, test natijasi) `@media print` uslubi qo'shing.

## O'zingizni tekshiring

```quiz
? `@media (max-width: 700px)` ichidagi qoidalar qachon ishlaydi?
+ Oyna 700px yoki undan tor bo'lganda
- Oyna 700px dan keng bo'lganda
- Faqat oyna aynan 700px bo'lganda
- Doim

? Mobile-first yondashuvda qaysi shart ko'p ishlatiladi?
- `max-width`
+ `min-width`
- `orientation`
- `print`

? Ikki shart ham bajarilishi kerak bo'lsa, ular nima bilan birlashtiriladi?
- Vergul
+ `and`
- `or`
- `+`

? Sahifa qog'ozga chiqarilayotgandagi uslub uchun?
- `@media screen`
+ `@media print`
- `@media paper`
- `@print`

? Media query asosiy qoidadan oldin yozilgan va bir xil og'irlikda. Natija?
- Media query baribir ustun turadi
+ Keyin yozilgan asosiy qoida media query'ni bosib ketadi
- Ikkala qoida aralashadi
- Xato beradi

? Tizimda qorong'i rejim yoqilganini aniqlash uchun?
- `@media (theme: dark)`
+ `@media (prefers-color-scheme: dark)`
- `@media (color: black)`
- `@media dark`
```

## Topshiriqlar

### 1. Rang almashtiruvchi fon · Oson

`body` foni odatda oq bo'lsin, 600px va undan tor oynada `#fef3c7`, 900px va undan keng oynada `#e0f2fe`.

```solution html
<style>
  body { background: white; font-family: Arial; }
  @media (max-width: 600px) { body { background: #fef3c7; } }
  @media (min-width: 900px) { body { background: #e0f2fe; } }
</style>
<p>Oyna kengligini o'zgartiring.</p>
```

### 2. Moslashuvchan menyu · Oson

Gorizontal menyu (flex qator) 500px dan tor oynada vertikal bo'lsin (`flex-direction: column`) va havolalar to'liq kenglikda.

```solution html
<style>
  .menyu { display: flex; gap: 6px; font-family: Arial; }
  .menyu a { padding: 8px 14px; background: #0f766e; color: white; text-decoration: none; border-radius: 6px; }
  @media (max-width: 500px) { .menyu { flex-direction: column; } }
</style>
<nav class="menyu"><a href="#">Bosh sahifa</a><a href="#">Kurslar</a><a href="#">Aloqa</a></nav>
```

### 3. Mobile-first kartalar · O'rtacha

Oltita karta: telefonda 1 ustun (flex, `flex-direction: column`), 560px dan 2 ustun, 860px dan 3 ustun (`flex-wrap: wrap` va karta kengligi `calc`). Faqat `min-width` ishlating.

```solution html
<style>
  * { box-sizing: border-box; }
  .kartalar { display: flex; flex-direction: column; gap: 12px; }
  .k { padding: 16px; background: #ede9fe; border-radius: 8px; font-family: Arial; }
  @media (min-width: 560px) {
    .kartalar { flex-direction: row; flex-wrap: wrap; }
    .k { width: calc((100% - 12px) / 2); }
  }
  @media (min-width: 860px) {
    .k { width: calc((100% - 24px) / 3); }
  }
</style>
<div class="kartalar">
  <div class="k">1</div><div class="k">2</div><div class="k">3</div>
  <div class="k">4</div><div class="k">5</div><div class="k">6</div>
</div>
```

### 4. Hover faqat sichqonchada · O'rtacha

Kartaning ustidagi «Batafsil» yozuvi sichqonchali qurilmalarda hover'da paydo bo'lsin (`@media (hover: hover)` ichida `opacity: 0` va hover'da `1`), sensorli ekranlarda esa doim ko'rinib tursin.

```solution html
<style>
  .karta { position: relative; width: 220px; padding: 20px; border-radius: 10px; background: #f1f5f9; font-family: Arial; }
  .batafsil { display: inline-block; margin-top: 8px; color: #2563eb; }
  @media (hover: hover) {
    .batafsil { opacity: 0; transition: opacity 0.2s; }
    .karta:hover .batafsil { opacity: 1; }
  }
</style>
<div class="karta">
  <h3>CSS kursi</h3>
  <a class="batafsil" href="#">Batafsil →</a>
</div>
```

### 5. To'liq moslashuvchan sahifa · Qiyin

Mobile-first sahifa yasang: sarlavha (telefonda markazda, 700px dan nom chapda va menyu o'ngda — flex, `space-between`), asosiy qism va yon panel (telefonda ustma-ust, 700px dan yonma-yon 3:1 nisbatda), qorong'i tizim rejimida ranglar o'zgaradigan o'zgaruvchilar (`prefers-color-scheme: dark`) va chop etishda menyu hamda yon panel yashirinsin (`@media print`).

```solution html
<style>
  :root { --fon: #ffffff; --matn: #0f172a; --panel: #f1f5f9; --urgu: #2563eb; }
  @media (prefers-color-scheme: dark) { :root { --fon: #0f172a; --matn: #e2e8f0; --panel: #1e293b; --urgu: #60a5fa; } }
  * { box-sizing: border-box; }
  body { margin: 0; background: var(--fon); color: var(--matn); font-family: Arial; }
  header { padding: 14px; text-align: center; border-bottom: 1px solid var(--panel); }
  header nav a { display: inline-block; margin: 6px; color: var(--urgu); text-decoration: none; }
  .tana { display: flex; flex-direction: column; gap: 14px; padding: 14px; }
  aside { padding: 12px; background: var(--panel); border-radius: 8px; }
  @media (min-width: 700px) {
    header { display: flex; justify-content: space-between; align-items: center; text-align: left; }
    .tana { flex-direction: row; }
    main { flex: 3; }
    aside { flex: 1; }
  }
  @media print {
    header nav, aside { display: none; }
    body { background: white; color: black; }
  }
</style>
<header>
  <strong>Bilimdon</strong>
  <nav><a href="#">Darslar</a><a href="#">Testlar</a><a href="#">Aloqa</a></nav>
</header>
<div class="tana">
  <main><h2>Asosiy kontent</h2><p>Bu sahifa telefon, kompyuter, qorong'i rejim va chop etishga moslashadi.</p></main>
  <aside><h3>Yangiliklar</h3><p>Yangi darslar qo'shildi.</p></aside>
</div>
```
