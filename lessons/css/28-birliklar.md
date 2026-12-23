---
title: CSS birliklari — mutlaq va nisbiy o'lchamlar
part: qiymatlar
summary: Uzunlik birliklari; son va birlik orasida probel yo'qligi, 0 da birlik shart emasligi; mutlaq birliklar (px, cm, mm, in, pt, pc); nisbiy birliklar (em, rem, %, vw, vh, vmin, vmax, ch, ex, lh); qaysi joyda qaysi birlikni tanlash
minutes: 25
w3s: css_units css_units_absolute css_units_relative
---

CSS'da o'lcham beriladigan joylar ko'p: `width`, `margin`, `padding`, `font-size`, `border-width`. Har bir qiymat son va **birlik** dan iborat: `16px`, `1.5rem`, `50%`. Birlik ikki xil bo'ladi: **mutlaq** — doim bir xil o'lcham, va **nisbiy** — boshqa narsaga (shrift, ota-element, oyna) nisbatan hisoblanadigan o'lcham.

## Qoidalar

1. Son va birlik **qo'shib** yoziladi: `12px` to'g'ri, `12 px` — xato, qoida ishlamaydi.
2. Nol qiymatda birlik shart emas: `margin: 0;`. Boshqa sonlarda birlik **majburiy** (`line-height` kabi ba'zi xususiyatlardan tashqari).
3. Mutlaq birliklar: `px` (piksel), `cm`, `mm`, `in` (dyuym), `pt` (punkt), `pc` (pika). Ekran uchun amalda faqat `px` ishlatiladi; qolganlari chop etish uchun.
4. `em` — elementning o'z shrift o'lchamiga nisbatan (`font-size` da esa ota-element shriftiga nisbatan); `rem` — `html` elementining shrift o'lchamiga nisbatan.
5. `%` — odatda ota-elementga nisbatan: `width: 50%` — ota kengligining yarmi.
6. Oyna birliklari: `vw` — oyna kengligining 1%, `vh` — balandligining 1%, `vmin`/`vmax` — ularning kichigi/kattasining 1%.
7. `ch` — «0» raqamining eni (matn kengligini belgilashda qulay), `ex` — kichik «x» harfining balandligi, `lh` — qator balandligi.

## Mutlaq birliklar

```html
<style>
  .chiziq { height: 14px; background: #2563eb; margin: 6px 0; color: white; font: 11px/14px Arial; padding-left: 4px; }
</style>
<div class="chiziq" style="width: 96px;">96px</div>
<div class="chiziq" style="width: 1in;">1in = 96px</div>
<div class="chiziq" style="width: 2.54cm;">2.54cm = 1in</div>
<div class="chiziq" style="width: 25.4mm;">25.4mm = 1in</div>
<div class="chiziq" style="width: 72pt;">72pt = 1in</div>
<div class="chiziq" style="width: 6pc;">6pc = 1in</div>
```

| Birlik | Nomi | Nimaga teng |
|---|---|---|
| `px` | piksel | 1/96 dyuym |
| `in` | dyuym | 96px |
| `cm` | santimetr | taxminan 37.8px |
| `mm` | millimetr | 1/10 cm |
| `pt` | punkt | 1/72 dyuym |
| `pc` | pika | 12pt |

Oltita chiziq ham bir xil uzunlikda. Ekrandagi «1cm» chizg'ichdagi haqiqiy santimetrga teng bo'lishi shart emas — u ekran zichligiga bog'liq. Shuning uchun `cm`, `mm`, `pt` faqat chop etiladigan sahifalarda ma'noli.

## em va rem

```html
<style>
  html { font-size: 16px; }
  .ota { font-size: 20px; border: 1px dashed #94a3b8; padding: 6px; }
  .em { font-size: 1.5em; }
  .rem { font-size: 1.5rem; }
  .ichma { font-size: 1.2em; }
  .tugma { font-size: 14px; padding: 0.5em 1em; background: #16a34a; color: white; border: none; border-radius: 0.4em; }
  .katta { font-size: 22px; }
</style>
<div class="ota">
  ota: 20px
  <p class="em">1.5em = 30px (ota-element 20px × 1.5)</p>
  <p class="rem">1.5rem = 24px (html 16px × 1.5)</p>
  <div class="ichma">1.2em = 24px <div class="ichma">1.2em = 28.8px <div class="ichma">1.2em = 34.56px — o'sib boradi</div></div></div>
</div>
<p><button class="tugma" type="button">14px tugma</button> <button class="tugma katta" type="button">22px tugma</button></p>
```

* `em` ichma-ich ko'payib boradi: 20 × 1.2 × 1.2 × 1.2. Bu ba'zan kutilmagan katta matnga olib keladi;
* `rem` qayerda yozilmasin, doim `html` dan hisoblanadi — shuning uchun shrift o'lchamlari uchun `rem` qulay;
* tugmalarda padding `em` da: shrift kattalashsa, padding ham o'zi kattalashdi va tugma nisbati saqlandi.

## Foiz va oyna birliklari

```html
<style>
  .ota2 { width: 300px; background: #f1f5f9; padding: 4px; }
  .foiz { width: 50%; background: #fde68a; margin: 4px 0; }
  .vw { width: 50vw; background: #bbf7d0; margin: 4px 0; }
  .vh { height: 20vh; background: #bfdbfe; margin: 4px 0; }
  .matn { max-width: 30ch; background: #fce7f3; padding: 4px; }
</style>
<div class="ota2">
  ota: 300px
  <div class="foiz">50% = 150px</div>
  <div class="vw">50vw — oyna kengligining yarmi</div>
</div>
<div class="vh">20vh — oyna balandligining 20%</div>
<p class="matn">max-width: 30ch — qator taxminan 30 ta belgidan uzun bo'lmaydi, shuning uchun o'qish qulay.</p>
```

* `50%` ota-elementga (300px) nisbatan — 150px;
* `50vw` ota-elementga qaramaydi — oyna kengligining yarmi; natija oynasini kengaytirsangiz o'zgaradi;
* `ch` — matn bloklari kengligi uchun qulay: o'qishga eng yaxshi qator uzunligi 45–75 belgi.

## Qaysi birlikni tanlash

| Nima uchun | Tavsiya | Nega |
|---|---|---|
| Shrift o'lchami | `rem` | foydalanuvchi brauzerda shriftni kattalashtirsa, sayt ham moslashadi |
| Tugma va maydon paddingi | `em` | shrift bilan birga o'zgaradi |
| Chegara qalinligi, soya | `px` | aniq va ingichka bo'lishi kerak |
| Ustun kengligi | `%` yoki flex/grid | ota-elementga moslashadi |
| Butun ekranli bo'lim | `vh`, `vw` | oyna o'lchamiga bog'langan |
| Matn bloki kengligi | `ch` yoki `rem` bilan `max-width` | qator uzunligi o'qishga qulay |

## Nima qilish kerak

1. Shrift o'lchamlarini `rem` bilan bering, `html` ni 16px (yoki umuman yozmasdan) qoldiring.
2. Tugmalar paddingini `em` da yozing: `padding: 0.6em 1.2em;`.
3. Chegara va soyalarda `px` ishlating.
4. Son va birlik orasiga probel qo'ymang; nolda birlik yozmang.
5. **F12** → Computed bo'limida nisbiy birliklar qanday piksel qiymatga aylanganini ko'ring.

## O'zingizni tekshiring

```quiz
? Qaysi yozuv to'g'ri?
- `width: 20 px;`
+ `width: 20px;`
- `width: px20;`
- `width: 20;`

? `html` shrifti 16px. `2rem` necha piksel?
- 16px
+ 32px
- 20px
- ota-elementga bog'liq

? Ota-element shrifti 10px. Ichidagi elementning `font-size: 3em;` necha piksel?
+ 30px
- 48px
- 3px
- 16px

? Oyna kengligining yarmi qaysi qiymat?
- `50%`
+ `50vw`
- `50vh`
- `50em`

? Qaysi birlik mutlaq?
- `em`
- `vw`
+ `cm`
- `%`

? Shrift o'lchamlari uchun eng ko'p tavsiya qilinadigan birlik?
- `cm`
- `vh`
+ `rem`
- `pt`
```

## Topshiriqlar

### 1. Bir xil chiziqlar · Oson

Uchta chiziq yasang (balandligi 10px): `width` lari `2cm`, `20mm` va `0.787in`. Ular deyarli bir xil uzunlikda chiqishini tekshiring.

```solution html
<style>
  .ch { height: 10px; margin: 4px 0; background: #7c3aed; }
</style>
<div class="ch" style="width: 2cm;"></div>
<div class="ch" style="width: 20mm;"></div>
<div class="ch" style="width: 0.787in;"></div>
```

### 2. rem shkalasi · Oson

`html` shriftini 16px qiling. Beshta paragraf yozing: 0.75rem, 1rem, 1.25rem, 1.5rem, 2rem. Har birida o'lchamni pikselda yozing.

```solution html
<style>
  html { font-size: 16px; }
</style>
<p style="font-size: 0.75rem;">0.75rem = 12px</p>
<p style="font-size: 1rem;">1rem = 16px</p>
<p style="font-size: 1.25rem;">1.25rem = 20px</p>
<p style="font-size: 1.5rem;">1.5rem = 24px</p>
<p style="font-size: 2rem;">2rem = 32px</p>
```

### 3. Masshtablanadigan tugmalar · O'rtacha

Bitta `.tugma` class yozing: padding `0.6em 1.2em`, burchak `0.4em`, chegara `2px`. Uchta tugma yasang: shriftlari 12px, 16px, 24px. Tugmalar shriftga qarab mutanosib kattalashsin.

```solution html
<style>
  .tugma { padding: 0.6em 1.2em; border-radius: 0.4em; border: 2px solid #1d4ed8; background: #dbeafe; color: #1d4ed8; }
</style>
<button class="tugma" type="button" style="font-size: 12px;">Kichik</button>
<button class="tugma" type="button" style="font-size: 16px;">O'rta</button>
<button class="tugma" type="button" style="font-size: 24px;">Katta</button>
```

### 4. O'qishga qulay ustun · O'rtacha

Maqola blokini yozing: kengligi ko'pi bilan `60ch`, markazda, shrift `1.125rem`, qator balandligi 1.6, padding `1rem`. Ichida uzun paragraf.

```solution html
<style>
  article { max-width: 60ch; margin: 0 auto; padding: 1rem; font-size: 1.125rem; line-height: 1.6; }
</style>
<article>
  <p>Qator juda uzun bo'lsa, ko'z bir qatordan keyingisiga o'tishda adashadi. Shuning uchun maqolalarda matn ustuni taxminan 60 belgi kengligida qilinadi. ch birligi aynan shu maqsadda qulay: u shriftga qarab o'zi moslashadi.</p>
</article>
```

### 5. Butun ekranli kirish bo'limi · Qiyin

Saytning birinchi bo'limini yasang: balandligi oyna balandligining 60% (`60vh`), ichidagi hamma narsa markazda. Sarlavha o'lchami oyna kengligiga qarab o'zgarsin, lekin 1.5rem dan kichik va 3rem dan katta bo'lmasin (`font-size: clamp(1.5rem, 6vw, 3rem)` — 30-darsda batafsil). Izoh 1rem, tugma paddingi `em` da.

```solution html
<style>
  .kirish {
    height: 60vh;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
    background: #0f172a;
    color: white;
    font-family: Arial;
    padding: 0 1rem;
  }
  .kirish h1 { margin: 0; font-size: clamp(1.5rem, 6vw, 3rem); }
  .kirish p { font-size: 1rem; color: #cbd5e1; }
  .kirish a { font-size: 1.1rem; padding: 0.6em 1.4em; background: #facc15; color: #0f172a; text-decoration: none; border-radius: 0.5em; }
</style>
<section class="kirish">
  <h1>CSS'ni birga o'rganamiz</h1>
  <p>Har bir darsda misollar va topshiriqlar</p>
  <a href="#">Boshlash</a>
</section>
```
