---
title: Margin va padding — tashqi va ichki masofa
part: asoslar
summary: margin — element tashqarisidagi bo'sh joy; har tomon alohida va 1–4 qiymatli yozuv; margin: auto bilan markazlash; inherit; margin collapse (vertikal marginlar qo'shilishi); padding — ichki masofa; padding va width; box-sizing: border-box
minutes: 25
w3s: css_margin css_margin_collapse css_padding css_padding_box-sizing
---

Element atrofida ikki xil bo'sh joy bor. **Padding** — chegaraning ichida, kontent bilan chegara orasida. **Margin** — chegaraning tashqarisida, element bilan qo'shni elementlar orasida. Padding fon rangi bilan bo'yaladi, margin esa doim shaffof.

## Qoidalar

1. `margin` — tashqi masofa: `margin-top`, `margin-right`, `margin-bottom`, `margin-left`.
2. `padding` — ichki masofa: `padding-top`, `padding-right`, `padding-bottom`, `padding-left`.
3. Qisqa yozuvda 1–4 qiymat chegara bilan bir xil ishlaydi: tepa, o'ng, past, chap (soat mili bo'yicha).
4. `margin: 0 auto;` — kengligi berilgan blokni gorizontal markazga qo'yadi.
5. Margin manfiy bo'lishi mumkin (`-10px`), padding — **hech qachon** manfiy emas.
6. Ikki blokning vertikal marginlari ustma-ust tushsa qo'shilmaydi, **kattasi** qoladi (margin collapse). Gorizontal marginlarda bunday bo'lmaydi.
7. Standart holatda `width` faqat kontentga tegishli: padding va chegara unga **qo'shiladi**. `box-sizing: border-box` bilan padding va chegara kenglik ichida hisoblanadi.

## Margin

```html
<style>
  .ota { background: #e2e8f0; padding: 1px 0; }
  .m { background: #93c5fd; border: 1px solid #1d4ed8; }
</style>
<div class="ota">
  <div class="m" style="margin: 20px;">margin: 20px — to'rt tomondan 20px</div>
  <div class="m" style="margin: 10px 60px;">margin: 10px 60px — tepa/past 10, o'ng/chap 60</div>
  <div class="m" style="margin: 0 0 0 120px;">margin-left: 120px — faqat chapdan</div>
</div>
```

* kulrang fon — ota-element, ko'k bloklar orasidagi kulrang joy — marginlar;
* marginda ko'k fon yo'q: margin doim shaffof, uning ostida ota-elementning foni ko'rinadi.

### margin: auto

```html
<style>
  .markaz { width: 260px; margin: 10px auto; padding: 10px; background: #bbf7d0; border: 1px solid #15803d; }
  .ong { width: 200px; margin-left: auto; padding: 10px; background: #fde68a; }
</style>
<div class="markaz">width: 260px; margin: 10px auto — markazda</div>
<div class="ong">margin-left: auto — o'ng chetga suriladi</div>
```

* `auto` bo'sh qolgan joyni teng bo'lib beradi: chap va o'ng `auto` bo'lsa, blok o'rtaga keladi;
* faqat `margin-left: auto` — hamma bo'sh joy chapga beriladi, blok o'ngga suriladi;
* `auto` ishlashi uchun blokning kengligi (`width`) berilgan bo'lishi kerak, aks holda u butun qatorni egallaydi.

`margin-left: inherit;` — qiymatni ota-elementdan oladi.

## Marginlar qo'shilishi (collapse)

```html
<style>
  .a { margin-bottom: 40px; background: #fecaca; padding: 6px; }
  .b { margin-top: 20px; background: #c7d2fe; padding: 6px; }
  .yon { display: inline-block; margin: 0 20px; background: #fde68a; padding: 6px; }
</style>
<div class="a">margin-bottom: 40px</div>
<div class="b">margin-top: 20px — oradagi masofa 60px emas, 40px</div>
<p>
  <span class="yon">margin 0 20px</span><span class="yon">margin 0 20px</span>
  — yonma-yon: oradagi masofa 40px (qo'shiladi)
</p>
```

* vertikalda: `40px` va `20px` ustma-ust tushdi — kattasi, ya'ni 40px qoldi;
* gorizontalda marginlar qo'shiladi: 20 + 20 = 40px;
* ota-element va birinchi bola orasida ham shunday bo'ladi: bolaning `margin-top` i ota-elementdan tashqariga «chiqib ketadi». Buni ota-elementga `padding` yoki `border` berib to'xtatish mumkin.

## Padding

```html
<style>
  .p { background: #fef3c7; border: 2px solid #b45309; margin-bottom: 8px; }
</style>
<div class="p" style="padding: 0;">padding: 0 — matn chegaraga yopishgan</div>
<div class="p" style="padding: 16px;">padding: 16px — matn atrofida joy</div>
<div class="p" style="padding: 4px 40px;">padding: 4px 40px — tepa/past 4, yonlari 40</div>
<div class="p" style="padding: 10px 10px 30px 60px;">tepa 10, o'ng 10, past 30, chap 60</div>
```

Padding qismi elementning **fon rangida** bo'yaladi — shuning uchun sariq joy kattalashdi.

### Padding va kenglik

```html
<style>
  .k { width: 240px; padding: 20px; border: 5px solid #0f766e; background: #ccfbf1; margin-bottom: 8px; }
  .bb { box-sizing: border-box; }
</style>
<div class="k">width 240 + padding 40 + chegara 10 = 290px</div>
<div class="k bb">box-sizing: border-box — jami aynan 240px</div>
```

* birinchi blok kutilganidan keng: `width` faqat kontent kengligi, padding va chegara ustiga qo'shildi;
* ikkinchi blokda `border-box` — padding va chegara 240px **ichiga** joylashdi, kontent torroq bo'ldi;
* ko'p saytlarda hamma elementga shunday yoziladi: `* { box-sizing: border-box; }`.

## Nima qilish kerak

1. Matn chegaraga yopishib qolsa — `padding`, bloklar bir-biriga yopishib qolsa — `margin` qo'shing.
2. Kenglikni hisoblash oson bo'lishi uchun CSS boshida `* { box-sizing: border-box; }` yozing.
3. Sahifaning asosiy blokini `max-width` va `margin: 0 auto` bilan markazga qo'ying.
4. Ikki blok orasidagi masofa kutilganidan kichik bo'lsa, margin collapse sabab bo'lishi mumkin: marginni bitta blokka bering.
5. **F12** → Elements da elementni tanlang: pastdagi rangli to'rtburchakda margin (to'q sariq) va padding (yashil) ko'rinadi.

## O'zingizni tekshiring

```quiz
? Chegara bilan kontent orasidagi masofa qaysi xususiyat?
- margin
+ padding
- border-spacing
- gap

? `margin: 10px 20px 30px;` da chap margin necha?
- 10px
+ 20px
- 30px
- 0

? Kengligi 300px blokni markazga qo'yish uchun?
- `margin: auto 0;`
+ `margin: 0 auto;`
- `padding: 0 auto;`
- `align: center;`

? Birinchi blokda `margin-bottom: 30px`, ostidagisida `margin-top: 50px`. Oradagi masofa?
- 80px
+ 50px
- 30px
- 20px
> Vertikal marginlar qo'shilmaydi, kattasi qoladi.

? `width: 200px; padding: 10px; border: 2px solid;` — elementning to'liq kengligi (standart box-sizing)?
- 200px
- 212px
- 220px
+ 224px

? Qaysi qiymat noto'g'ri?
- `margin: -10px;`
+ `padding: -10px;`
- `margin: auto;`
- `padding: 0;`
```

## Topshiriqlar

### 1. Matnli karta · Oson

Fon rangi `#e0f2fe`, chegarasi 1px ko'k bo'lgan div yozing: ichki masofa 20px, pastidan 16px tashqi masofa. Ostiga xuddi shunday ikkinchi kartani qo'ying.

```solution html
<style>
  .karta { background: #e0f2fe; border: 1px solid #0284c7; padding: 20px; margin-bottom: 16px; }
</style>
<div class="karta">Birinchi karta</div>
<div class="karta">Ikkinchi karta</div>
```

### 2. Markazdagi blok · Oson

Kengligi 300px, fon oq, chegarasi 1px kulrang bo'lgan blokni sahifaning gorizontal markaziga qo'ying, tepadan 40px pastda. Sahifa foni `#f1f5f9`.

```solution html
<style>
  body { background: #f1f5f9; }
  .markaz { width: 300px; margin: 40px auto 0; padding: 16px; background: white; border: 1px solid #cbd5e1; }
</style>
<div class="markaz">Men markazdaman</div>
```

### 3. Teng ikki ustun · O'rtacha

Kengligi 400px ota-element ichida ikkita yonma-yon blok yozing (ota-elementga `display: flex` bering). Har biri `width: 50%`, `padding: 20px`, `border: 2px solid`. Bloklar ota-elementdan chiqib ketmasligi uchun `box-sizing` ni to'g'rilang.

```solution html
<style>
  .ota { width: 400px; display: flex; background: #f8fafc; }
  .ustun { width: 50%; padding: 20px; border: 2px solid #475569; box-sizing: border-box; }
</style>
<div class="ota">
  <div class="ustun">Chap</div>
  <div class="ustun">O'ng</div>
</div>
```

### 4. Tugma o'lchamlari · O'rtacha

Uchta havolani tugma ko'rinishida yozing: kichik (padding 4px 10px), o'rta (8px 18px), katta (14px 30px). Hammasining foni ko'k, matni oq, burchaklari 6px, orasida 8px gorizontal margin. Havolalar `display: inline-block` bo'lsin.

```solution html
<style>
  .tugma {
    display: inline-block;
    margin: 0 8px 8px 0;
    background: #2563eb;
    color: white;
    text-decoration: none;
    border-radius: 6px;
  }
  .kichik { padding: 4px 10px; }
  .orta { padding: 8px 18px; }
  .katta { padding: 14px 30px; }
</style>
<a class="tugma kichik" href="#">Kichik</a>
<a class="tugma orta" href="#">O'rta</a>
<a class="tugma katta" href="#">Katta</a>
```

### 5. Collapse'ni tuzatish · Qiyin

Quyidagi kodda bola elementning `margin-top: 30px` i ota-element (ko'k fon) ichida emas, tashqarisida paydo bo'ladi. Ota-elementga 1px padding qo'shib, masofa ko'k fon ichida ko'rinadigan qiling. So'ng ikki karta orasidagi masofa aniq 24px bo'lishi uchun marginni faqat bitta tomonga bering.

```solution html
<style>
  * { box-sizing: border-box; }
  .ota { background: #bfdbfe; padding: 1px 16px; }
  .bola { margin-top: 30px; background: white; padding: 10px; }
  .karta { background: #fde68a; padding: 10px; }
  .ikkinchi { margin-top: 24px; }
</style>
<div class="ota">
  <div class="bola">30px masofa endi ko'k fon ichida</div>
</div>
<div class="karta">Birinchi karta</div>
<div class="karta ikkinchi">Ikkinchi karta — oradagi masofa 24px</div>
```
