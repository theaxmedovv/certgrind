---
title: CSS matn — tekislash, bezak, harf o'lchami, oraliq va soya
part: matn
summary: color; text-align va text-align-last; direction; vertical-align; text-decoration (line, color, style, thickness); text-transform; text-indent, letter-spacing, line-height, word-spacing, white-space; text-shadow
minutes: 30
w3s: css_text css_text_align css_text_decoration css_text_decoration_styles css_text_transformation css_text_spacing css_text_shadow
---

Matnni bezash uchun CSS'da ko'p xususiyat bor: rang, tekislash, chiziq tortish, harflarni katta-kichik qilish, harflar va qatorlar orasidagi masofa, soya. Bu darsda shriftning o'zidan tashqari matnga tegishli hamma asosiy xususiyatlar o'rganiladi (shriftlar keyingi darsda).

## Qoidalar

1. `color` — matn rangi. Matn rangi va fon rangi orasida yetarli kontrast bo'lishi kerak.
2. `text-align` — gorizontal tekislash: `left`, `right`, `center`, `justify` (ikki chetga tekislash).
3. `vertical-align` — qator ichidagi element (rasm, `span`) ni vertikal joylashtiradi: `top`, `middle`, `bottom`, `baseline`.
4. `text-decoration` — chiziq: `underline` (ostida), `overline` (ustida), `line-through` (o'rtasidan), `none`. Rangi, uslubi va qalinligi alohida beriladi.
5. `text-transform` — harflar: `uppercase` (hammasi katta), `lowercase` (hammasi kichik), `capitalize` (har so'z bosh harfi katta).
6. Oraliqlar: `text-indent` (birinchi qator chekinishi), `letter-spacing` (harflar orasi), `word-spacing` (so'zlar orasi), `line-height` (qator balandligi).
7. `white-space: nowrap` — matn yangi qatorga o'tmaydi.
8. `text-shadow: x y xiralik rang;` — matn soyasi.

## Rang va tekislash

```html
<style>
  .m { border: 1px dashed #94a3b8; padding: 6px; margin: 6px 0; }
  .j { text-align: justify; width: 260px; }
</style>
<p class="m" style="text-align: left; color: #1d4ed8;">left — chapga (standart)</p>
<p class="m" style="text-align: center; color: #15803d;">center — markazga</p>
<p class="m" style="text-align: right; color: #b91c1c;">right — o'ngga</p>
<p class="m j">justify — har bir qator ikkala chetga tekislanadi, so'zlar orasidagi bo'sh joy kengayadi. Gazeta va kitoblarda ko'p uchraydi.</p>
```

* `text-align` matnni **blok ichida** tekislaydi — blokning o'zini emas;
* `justify` da oxirgi qator odatdagidek chapda qoladi. Uni boshqarish uchun `text-align-last: right;` yoki `center` yoziladi.

### Yo'nalish va vertikal tekislash

```html
<style>
  .r { direction: rtl; unicode-bidi: bidi-override; border: 1px dashed #94a3b8; padding: 6px; }
  img { width: 40px; border: 1px solid #cbd5e1; }
</style>
<p class="r">Bu matn o'ngdan chapga</p>
<p>baseline <img src="/static/img/frontend/olma.svg" alt="olma"> matn</p>
<p>top <img src="/static/img/frontend/olma.svg" alt="olma" style="vertical-align: top;"> matn</p>
<p>middle <img src="/static/img/frontend/olma.svg" alt="olma" style="vertical-align: middle;"> matn</p>
<p>bottom <img src="/static/img/frontend/olma.svg" alt="olma" style="vertical-align: bottom;"> matn</p>
```

* `direction: rtl` — arab va ibroniy kabi o'ngdan yoziladigan tillar uchun;
* `vertical-align` faqat qator ichidagi (inline) elementlarga va jadval kataklariga ishlaydi — blokni markazlamaydi.

## Matnni bezash

```html
<style>
  p { font-size: 18px; margin: 8px 0; }
</style>
<p style="text-decoration: underline;">underline — ostida chiziq</p>
<p style="text-decoration: overline;">overline — ustida chiziq</p>
<p style="text-decoration: line-through;">line-through — o'chirilgan narx: 120 000 so'm</p>
<p style="text-decoration: underline overline;">ikkalasi birga</p>
<p style="text-decoration: underline wavy red;">wavy red — imlo xatosidek to'lqinli chiziq</p>
<p style="text-decoration-line: underline; text-decoration-style: double; text-decoration-color: #2563eb; text-decoration-thickness: 3px;">uzun yozuv: double, ko'k, 3px</p>
<p><a href="#" style="text-decoration: none;">text-decoration: none — chiziqsiz havola</a></p>
```

* qisqa yozuv tartibi: chiziq turi, uslub, rang, qalinlik — `text-decoration: underline dotted green 2px;`;
* uslublar: `solid`, `double`, `dotted`, `dashed`, `wavy`;
* havoladan chiziqni olib tashlasangiz, uni boshqa yo'l bilan ajratib qo'ying (rang yoki qalinlik) — aks holda u oddiy matndan farq qilmaydi.

## Harflar o'lchami (transformatsiya)

```html
<p style="text-transform: uppercase;">bu matn katta harflarda chiqadi</p>
<p style="text-transform: lowercase;">BU MATN KICHIK HARFLARDA CHIQADI</p>
<p style="text-transform: capitalize;">har bir so'zning bosh harfi katta</p>
```

HTML'da matn o'zgarmaydi — faqat ko'rinishi o'zgaradi. Nusxa olinganda yoki qidiruvda asl matn ishlatiladi.

## Oraliqlar

```html
<style>
  .b { border-left: 3px solid #a855f7; padding-left: 8px; margin: 10px 0; }
</style>
<p class="b" style="text-indent: 40px;">text-indent: 40px — faqat birinchi qator 40px ichkaridan boshlanadi. Keyingi qatorlar chetdan boshlanadi, xuddi kitobdagi xatboshi kabi.</p>
<p class="b" style="letter-spacing: 5px;">letter-spacing: 5px</p>
<p class="b" style="letter-spacing: -1px;">letter-spacing: -1px — siqilgan</p>
<p class="b" style="word-spacing: 20px;">word-spacing: 20px — so'zlar orasi keng</p>
<p class="b" style="line-height: 0.9;">line-height: 0.9 — qatorlar bir-biriga juda yaqin, o'qish qiyin bo'ladi. Uzun matnda bu ayniqsa sezilarli.</p>
<p class="b" style="line-height: 1.8;">line-height: 1.8 — qatorlar orasi keng, uzun matnni o'qish oson. Ko'p saytlarda 1.5–1.7 ishlatiladi.</p>
<p class="b" style="white-space: nowrap; overflow: hidden;">white-space: nowrap — bu matn qancha uzun bo'lsa ham yangi qatorga o'tmaydi va chetdan chiqib ketadi</p>
```

* `line-height` birliksiz son bilan yoziladi (`1.6`) — u shrift o'lchamiga ko'paytiriladi;
* `white-space: pre` — matndagi probel va yangi qatorlar HTML'da qanday yozilgan bo'lsa, shunday chiqadi.

## Matn soyasi

```html
<style>
  h2 { font-size: 30px; margin: 10px 0; font-family: Arial; }
</style>
<h2 style="text-shadow: 2px 2px gray;">2px 2px gray</h2>
<h2 style="text-shadow: 2px 2px 6px #f97316;">2px 2px 6px — xira soya</h2>
<h2 style="color: white; text-shadow: 1px 1px 3px black;">oq matn — qora soya bilan o'qiladi</h2>
<h2 style="color: white; text-shadow: 0 0 6px #2563eb;">0 0 6px — nur sochish</h2>
<h2 style="text-shadow: 1px 1px 0 #ef4444, 3px 3px 0 #3b82f6;">ikki qatlamli soya</h2>
```

* birinchi qiymat — o'ngga siljish, ikkinchisi — pastga, uchinchisi — xiralik, oxirida — rang;
* bir nechta soya vergul bilan ajratiladi.

## Nima qilish kerak

1. Asosiy matn uchun `line-height: 1.6;` bering — uzun matn o'qishga qulay bo'ladi.
2. Sarlavhalarni `text-align: center` bilan markazlang, uzun matnni esa chapda qoldiring.
3. Tugma va menyularda katta harf kerak bo'lsa, HTML'da katta harf bilan yozmang — `text-transform: uppercase` ishlating.
4. Eski narxni `text-decoration: line-through` bilan ko'rsating.
5. Rasm ustidagi oq matnni o'qiladigan qilish uchun unga yengil `text-shadow` bering.

## O'zingizni tekshiring

```quiz
? Matnni ikki chetga tekislash uchun?
- `text-align: center;`
+ `text-align: justify;`
- `text-align: both;`
- `text-indent: justify;`

? Havola ostidagi chiziqni olib tashlash uchun?
- `text-transform: none;`
- `text-underline: none;`
+ `text-decoration: none;`
- `border-bottom: none;`

? `text-transform: capitalize;` nima qiladi?
- Hamma harflarni katta qiladi
+ Har so'zning birinchi harfini katta qiladi
- Faqat birinchi harfni katta qiladi
- Harflarni kursiv qiladi

? Faqat birinchi qatorni ichkaridan boshlash uchun?
- `padding-left`
- `letter-spacing`
+ `text-indent`
- `word-spacing`

? `text-shadow: 3px 3px 5px red;` da `5px` nima?
- O'ngga siljish
- Pastga siljish
+ Xiralik
- Soya qalinligi

? Matn yangi qatorga o'tmasligi uchun?
+ `white-space: nowrap;`
- `line-height: 0;`
- `text-wrap: none;`
- `overflow: nowrap;`
```

## Topshiriqlar

### 1. Markazdagi sarlavha · Oson

`h1` ni markazga qo'ying, rangini `#0f766e` qiling va hamma harflarini katta harf qiling (HTML'da kichik harflar bilan yozing).

```solution html
<style>
  h1 { text-align: center; color: #0f766e; text-transform: uppercase; }
</style>
<h1>mening sahifam</h1>
```

### 2. Narx yorlig'i · Oson

Eski narxni (`150 000 so'm`) kulrang va o'rtasidan chizilgan, yangi narxni (`99 000 so'm`) qizil va qalin qilib yonma-yon yozing.

```solution html
<style>
  .eski { color: gray; text-decoration: line-through; }
  .yangi { color: #dc2626; font-weight: bold; margin-left: 8px; }
</style>
<p><span class="eski">150 000 so'm</span><span class="yangi">99 000 so'm</span></p>
```

### 3. O'qishga qulay maqola · O'rtacha

Ikki xatboshili maqola yozing: kengligi ko'pi bilan 520px, qator balandligi 1.7, har xatboshining birinchi qatori 30px ichkaridan, matn ikki chetga tekislangan, rang `#334155`.

```solution html
<style>
  article { max-width: 520px; color: #334155; line-height: 1.7; }
  article p { text-indent: 30px; text-align: justify; margin: 0 0 8px; }
</style>
<article>
  <p>Toshkent — O'zbekistonning poytaxti va eng katta shahri. Shahar tarixi ikki ming yildan ko'proq davrni o'z ichiga oladi.</p>
  <p>Bugun Toshkentda metro, ko'plab bog'lar, muzeylar va teatrlar bor. Har yili shaharga minglab sayyohlar keladi.</p>
</article>
```

### 4. Bezakli chiziqlar · O'rtacha

Uchta havola yozing va chiziqlarini bezang: birinchisi — 2px ko'k shtrix ostki chiziq, ikkinchisi — to'lqinli qizil, uchinchisi — chiziqsiz, lekin qalin va binafsha rangli. Chiziq matndan 4px pastda bo'lsin (`text-underline-offset: 4px`).

```solution html
<style>
  a { margin-right: 16px; text-underline-offset: 4px; }
  .a1 { text-decoration: underline dashed #2563eb 2px; }
  .a2 { text-decoration: underline wavy #dc2626; }
  .a3 { text-decoration: none; font-weight: bold; color: #7c3aed; }
</style>
<a class="a1" href="#">Shtrix</a>
<a class="a2" href="#">To'lqin</a>
<a class="a3" href="#">Chiziqsiz</a>
```

### 5. Banner yozuvi · Qiyin

Fon rasmi `manzara.svg` bo'lgan banner (balandligi 180px, `background-size: cover`) ustiga sarlavha yozing: oq, 36px, markazda, katta harflarda, harflar orasi 4px, ostida o'qilishi uchun `0 2px 6px rgba(0, 0, 0, 0.7)` soya. Sarlavha ostida kichik izoh: harflar orasi 1px, rang oq, soyasi ham bor.

```solution html
<style>
  .banner {
    height: 180px;
    background: #475569 url("/static/img/frontend/manzara.svg") center / cover;
    display: flex;
    flex-direction: column;
    justify-content: center;
    text-align: center;
    color: white;
    font-family: Arial;
  }
  .banner h1 {
    margin: 0;
    font-size: 36px;
    text-transform: uppercase;
    letter-spacing: 4px;
    text-shadow: 0 2px 6px rgba(0, 0, 0, 0.7);
  }
  .banner p { margin: 6px 0 0; letter-spacing: 1px; text-shadow: 0 1px 4px rgba(0, 0, 0, 0.7); }
</style>
<div class="banner">
  <h1>Tog'larga sayohat</h1>
  <p>Yozgi lager — iyul oyida</p>
</div>
```
