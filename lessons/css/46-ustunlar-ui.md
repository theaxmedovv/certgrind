---
title: Ko'p ustunli matn va foydalanuvchi interfeysi xususiyatlari
part: advanced
summary: Gazeta kabi ustunlar — column-count, column-width, columns qisqa yozuvi, column-gap; ustunlar orasidagi chiziq — column-rule (width, style, color); column-span: all; break-inside: avoid; foydalanuvchi interfeysi — resize (both, horizontal, vertical), outline-offset, cursor, user-select, accent-color, caret-color
minutes: 25
w3s: css3_multiple_columns css3_multiple_columns_rules css3_user_interface
---

Gazeta va jurnallarda uzun matn bir nechta tor ustunga bo'linadi — tor qatorlarni o'qish oson. CSS'da buning uchun maxsus xususiyatlar bor: matn o'zi ustunlarga bo'linadi va biri to'lganda keyingisiga o'tadi. Darsning ikkinchi qismida foydalanuvchi bilan muloqotga oid kichik, lekin foydali xususiyatlar o'rganiladi: blok o'lchamini sichqoncha bilan o'zgartirish, kursor turi, belgilash va forma elementlari rangi.

## Qoidalar

1. `column-count: 3;` — matn 3 ta teng ustunga bo'linadi.
2. `column-width: 180px;` — ustun **kamida** 180px bo'lsin; brauzer sig'adigancha ustun yasaydi (tor ekranda bitta, keng ekranda ko'proq). Qisqa yozuv: `columns: 180px 3;` (kenglik va ko'pi bilan nechta).
3. `column-gap: 30px;` — ustunlar orasidagi masofa (standart taxminan 1em).
4. `column-rule: 1px solid #ccc;` — ustunlar orasidagi chiziq; `border` kabi uchta qismdan iborat: `column-rule-width`, `column-rule-style`, `column-rule-color`. Chiziq joy egallamaydi — u `column-gap` o'rtasida chiziladi.
5. `column-span: all;` — sarlavha barcha ustunlar ustidan cho'ziladi. `break-inside: avoid;` — blok (rasm, karta) ikki ustunga bo'linib ketmaydi.
6. `resize: both | horizontal | vertical | none;` — foydalanuvchi blok o'lchamini burchakdan tortib o'zgartira oladi. Ishlashi uchun `overflow` `visible` dan boshqa bo'lishi kerak (masalan, `auto`).
7. Boshqa UI xususiyatlari: `outline-offset` (outline va chegara orasidagi masofa — 8-dars), `cursor` (`pointer`, `help`, `not-allowed`, `grab`, `text`...), `user-select: none` (matnni belgilab bo'lmaydi), `accent-color` (checkbox, radio, range rangi), `caret-color` (matn kursori rangi).

## Ustunlar

```html
<style>
  .gazeta { column-count: 3; column-gap: 24px; font: 13px/1.6 Georgia, serif; text-align: justify; }
  .gazeta h3 { column-span: all; margin: 0 0 8px; font: bold 20px Arial; border-bottom: 2px solid #0f172a; padding-bottom: 4px; }
  .gazeta p { margin: 0 0 8px; }
</style>
<article class="gazeta">
  <h3>Maktabda dasturlash haftaligi o'tdi</h3>
  <p>O'tgan hafta maktabimizda dasturlash haftaligi bo'lib o'tdi. Unda yetti sinfdan yuzdan ortiq o'quvchi qatnashdi. Har kuni yangi mavzu: HTML, CSS, Python va kichik o'yinlar yaratish.</p>
  <p>Eng ko'p qiziqish uyg'otgan mashg'ulot CSS animatsiyalari bo'ldi. O'quvchilar aylanuvchi kartalar, yuklanish belgilari va svetofor yasashdi. Ba'zilari o'z ismlarini harakatlanuvchi yozuv qilib ko'rsatdi.</p>
  <p>Haftalik so'nggida eng yaxshi loyihalar ko'rgazmasi tashkil qilindi. G'oliblar maxsus sertifikat va kitoblar bilan taqdirlandi. Keyingi haftalik bahorda bo'lib o'tishi rejalashtirilgan.</p>
</article>
```

* matn uchta ustunga bo'lindi va birinchisi to'lgach ikkinchisiga «oqib» o'tdi;
* `column-span: all` — sarlavha uchala ustun ustida turibdi;
* natija oynasini toraytiring: ustunlar soni o'zgarmaydi, ular faqat torayadi.

### column-width — moslashuvchan ustunlar

```html
<style>
  .mos { columns: 160px; column-gap: 20px; column-rule: 1px dashed #94a3b8; font: 13px/1.6 Arial; }
  .mos p { margin: 0 0 8px; }
  .mos .karta { break-inside: avoid; padding: 10px; margin-bottom: 10px; border-radius: 8px; background: #e0f2fe; }
</style>
<div class="mos">
  <div class="karta"><b>HTML</b> — sahifa tuzilishi: sarlavhalar, paragraflar, ro'yxatlar, jadvallar va formalar.</div>
  <div class="karta"><b>CSS</b> — sahifa ko'rinishi: ranglar, shriftlar, joylashuv, animatsiya.</div>
  <div class="karta"><b>Python</b> — dasturlash tili: o'zgaruvchilar, sikllar, funksiyalar va fayllar bilan ishlash.</div>
  <div class="karta"><b>PCEP</b> — Python bo'yicha xalqaro sertifikat imtihoniga tayyorgarlik.</div>
  <div class="karta"><b>Testlar</b> — o'z bilimingizni tekshiring va natijalaringizni kuzating.</div>
</div>
```

* `columns: 160px` — ustun kamida 160px: keng oynada 3–4 ustun, tor oynada 1–2;
* `column-rule` — ustunlar orasidagi shtrix chiziq;
* `break-inside: avoid` — kartalar ikki ustun orasida bo'linib ketmaydi (busiz karta yarmi bir ustunda, yarmi keyingisida qolishi mumkin).

Ustunlar uzun **matn** uchun yaxshi. Kartalar to'ri uchun esa flexbox yoki grid (49–53-darslar) qulayroq — ularda tartib chapdan o'ngga, ustunlarda esa tepadan pastga.

## Foydalanuvchi interfeysi

```html
<style>
  .rz { width: 200px; height: 80px; margin: 6px; padding: 8px; border: 2px solid #94a3b8; overflow: auto; font: 13px Arial; display: inline-block; vertical-align: top; }
  textarea.rz { display: inline-block; }
  .ofs { margin: 16px; padding: 8px 14px; border: 2px solid #2563eb; outline: 2px dashed #f97316; outline-offset: 6px; display: inline-block; font: 14px Arial; }
</style>
<div class="rz" style="resize: both;">resize: both — o'ng pastki burchakdan torting</div>
<div class="rz" style="resize: horizontal;">resize: horizontal — faqat eniga</div>
<textarea class="rz" style="resize: vertical;" aria-label="Izoh">textarea: faqat bo'yiga</textarea>
<textarea class="rz" style="resize: none;" aria-label="O'zgarmas">resize: none — o'zgarmaydi</textarea>
<div class="ofs">outline-offset: 6px</div>
```

* `textarea` da `resize` standart yoqilgan; maketni buzmasligi uchun ko'pincha `resize: vertical` qilib qo'yiladi;
* oddiy `div` da `resize` faqat `overflow: auto` (yoki `hidden`, `scroll`) bilan ishlaydi;
* `outline-offset` — to'q sariq shtrix outline ko'k chegaradan 6px uzoqda.

### cursor, user-select, accent-color, caret-color

```html
<style>
  .kursor span { display: inline-block; margin: 3px; padding: 8px 10px; border: 1px solid #cbd5e1; border-radius: 6px; font: 13px Arial; }
  .tanlanmas { user-select: none; padding: 8px; background: #fef3c7; font: 13px Arial; margin: 8px 0; }
  .shakl { accent-color: #db2777; font: 14px Arial; }
  .shakl input[type="text"] { caret-color: #db2777; padding: 6px; border: 1px solid #cbd5e1; border-radius: 6px; }
</style>
<div class="kursor">
  <span style="cursor: pointer;">pointer</span><span style="cursor: help;">help</span><span style="cursor: not-allowed;">not-allowed</span>
  <span style="cursor: grab;">grab</span><span style="cursor: move;">move</span><span style="cursor: text;">text</span>
  <span style="cursor: wait;">wait</span><span style="cursor: zoom-in;">zoom-in</span><span style="cursor: crosshair;">crosshair</span>
</div>
<p class="tanlanmas">Bu matnni sichqoncha bilan belgilab bo'lmaydi (user-select: none).</p>
<form class="shakl">
  <label><input type="checkbox" checked> Checkbox</label>
  <label><input type="radio" name="r" checked> Radio</label>
  <input type="range" aria-label="Daraja">
  <input type="text" placeholder="Kursor pushti" aria-label="Matn">
</form>
```

* har bir so'z ustiga keling — kursor ko'rinishi o'zgaradi;
* `user-select: none` — tugma va menyular matni tasodifan belgilanib qolmasligi uchun; oddiy matnga bermang;
* `accent-color` — bitta qator bilan checkbox, radio va slayder rangini o'zgartirdi;
* `caret-color` — matn maydonidagi miltillovchi kursor rangi.

## Nima qilish kerak

1. Uzun maqola matnini keng ekranda `columns: 240px` bilan ustunlarga bo'lib ko'ring.
2. Ustunlarda sarlavhaga `column-span: all`, rasm va kartalarga `break-inside: avoid` bering.
3. Formadagi `textarea` larga `resize: vertical` qo'ying.
4. Saytingiz rangini forma elementlariga `accent-color` bilan bering.
5. Har bir interaktiv element uchun mos `cursor` tanlang: bosiladigan — `pointer`, ishlamaydigan — `not-allowed`.

## O'zingizni tekshiring

```quiz
? Matnni 4 ta ustunga bo'lish uchun?
- `columns-number: 4;`
+ `column-count: 4;`
- `display: columns(4);`
- `column-width: 4;`

? Ustunlar orasiga chiziq chizish uchun?
- `column-border`
+ `column-rule`
- `column-line`
- `border-column`

? Sarlavha hamma ustunlar ustidan cho'zilishi uchun?
+ `column-span: all;`
- `column-count: 1;`
- `width: 100%;`
- `break-inside: avoid;`

? `div` da `resize: both;` ishlashi uchun yana nima kerak?
- `position: relative;`
+ `overflow` ning `visible` dan boshqa qiymati (masalan, `auto`)
- `display: flex;`
- `cursor: move;`

? Checkbox va radio tugmalar rangini o'zgartirish uchun?
- `color`
- `caret-color`
+ `accent-color`
- `background-color`
```

## Topshiriqlar

### 1. Ikki ustunli maqola · Oson

Uchta paragrafli maqolani ikki ustunga bo'ling: `column-count: 2`, oraliq 30px, ustunlar orasida 1px kulrang chiziq.

```solution html
<style>
  .maqola { column-count: 2; column-gap: 30px; column-rule: 1px solid #cbd5e1; font: 14px/1.6 Georgia, serif; }
  .maqola p { margin: 0 0 10px; }
</style>
<div class="maqola">
  <p>Birinchi paragraf. Kuz kelishi bilan maktab hovlisi sariq barglarga to'ladi va o'quvchilar yangi o'quv yiliga tayyorgarlik ko'rishadi.</p>
  <p>Ikkinchi paragraf. Bu yil maktabda yangi kompyuter xonasi ochildi. Unda yigirma beshta kompyuter va interaktiv doska bor.</p>
  <p>Uchinchi paragraf. Dasturlash to'garagiga yozilish davom etmoqda. Mashg'ulotlar haftada ikki marta bo'ladi.</p>
</div>
```

### 2. O'lchami o'zgaradigan izoh maydoni · Oson

`textarea` yasang: kengligi 100%, balandligi 80px, faqat vertikal o'zgaradi (`resize: vertical`), fokusda pushti kursor (`caret-color`) va ko'k chegara.

```solution html
<style>
  textarea { width: 100%; height: 80px; box-sizing: border-box; padding: 8px; border: 2px solid #cbd5e1; border-radius: 6px; resize: vertical; caret-color: #db2777; font: 14px Arial; }
  textarea:focus { border-color: #2563eb; outline: none; }
</style>
<label for="izoh">Izoh</label>
<textarea id="izoh"></textarea>
```

### 3. Moslashuvchan ustunlar · O'rtacha

Oltita kartani `columns: 150px` bilan ustunlarga joylang. Kartalar bo'linmasin (`break-inside: avoid`), har xil balandlikda bo'lsin (har xil uzunlikdagi matn), ustunlar orasida 16px.

```solution html
<style>
  .devor { columns: 150px; column-gap: 16px; }
  .k { break-inside: avoid; margin-bottom: 16px; padding: 12px; border-radius: 8px; background: #f1f5f9; font: 14px Arial; }
</style>
<div class="devor">
  <div class="k">Qisqa karta</div>
  <div class="k">Bu karta biroz uzunroq, chunki unda ikki qator matn bor.</div>
  <div class="k">O'rtacha karta matni</div>
  <div class="k">Eng uzun karta: unda bir nechta gap bor. Ustunlar tepadan pastga to'ldiriladi va kartalar bo'linmaydi.</div>
  <div class="k">Yana bir karta</div>
  <div class="k">Oxirgi karta, ikki qatorli matn bilan.</div>
</div>
```

### 4. Rangli forma elementlari · O'rtacha

Ro'yxatdan o'tish formasidagi uchta checkbox, ikkita radio va bitta range elementiga `accent-color: #16a34a` bering. Yuborish tugmasi `cursor: pointer`, ishlamaydigan tugma `cursor: not-allowed` va xira bo'lsin.

```solution html
<style>
  form { accent-color: #16a34a; font: 14px Arial; }
  form label { display: block; margin: 4px 0; }
  button { padding: 8px 16px; border: none; border-radius: 6px; background: #16a34a; color: white; cursor: pointer; }
  button:disabled { opacity: 0.5; cursor: not-allowed; }
</style>
<form>
  <label><input type="checkbox" checked> HTML</label>
  <label><input type="checkbox"> CSS</label>
  <label><input type="checkbox"> Python</label>
  <label><input type="radio" name="d" checked> Boshlovchi</label>
  <label><input type="radio" name="d"> O'rta</label>
  <label>Daraja <input type="range"></label>
  <button type="button">Yuborish</button>
  <button type="button" disabled>Kuting</button>
</form>
```

### 5. Gazeta sahifasi · Qiyin

Gazeta sahifasi yasang: yuqorida katta nom (barcha ustunlar ustida, `column-span: all`, pastida qalin chiziq), uch ustunli matn (`column-count: 3`, ustunlar orasida 1px chiziq, `text-align: justify`), ikkinchi paragraf boshida katta bosh harf (`::first-letter`, 21-dars), ustunlar ichida bo'linmaydigan rasm (`manzara.svg`, `break-inside: avoid`, ostida izoh). 500px dan tor oynada bitta ustun bo'lsin.

```solution html
<style>
  .gazeta { column-count: 3; column-gap: 24px; column-rule: 1px solid #cbd5e1; font: 13px/1.6 Georgia, serif; text-align: justify; }
  .gazeta h1 { column-span: all; margin: 0 0 10px; padding-bottom: 6px; border-bottom: 4px double #0f172a; font: bold 30px Georgia, serif; text-align: center; }
  .gazeta p { margin: 0 0 8px; }
  .gazeta .bosh::first-letter { float: left; font-size: 42px; line-height: 0.9; margin-right: 4px; font-weight: bold; }
  .gazeta figure { break-inside: avoid; margin: 0 0 8px; }
  .gazeta img { display: block; width: 100%; height: auto; }
  .gazeta figcaption { font-size: 11px; color: #475569; text-align: center; }
  @media (max-width: 500px) { .gazeta { column-count: 1; } }
</style>
<article class="gazeta">
  <h1>Maktab xabarlari</h1>
  <p>Maktabimizda yangi o'quv yili tantanali ravishda boshlandi. Birinchi sinf o'quvchilari ota-onalari bilan maktab hovlisiga yig'ilishdi.</p>
  <p class="bosh">Direktor o'z nutqida bu yil maktabda ochilgan yangi to'garaklar haqida gapirdi: dasturlash, robototexnika va ingliz tili. Har bir to'garakka yozilish bepul.</p>
  <figure>
    <img src="/static/img/frontend/manzara.svg" alt="Maktab sayohati">
    <figcaption>O'quvchilar tog'larga sayohatda</figcaption>
  </figure>
  <p>Kuz oyida maktab o'quvchilari Chimyon tog'lariga sayohat qilishdi. Sayohat davomida ular tabiat haqida ko'p yangi narsalarni bilib olishdi.</p>
  <p>Keyingi sonimizda dasturlash haftaligi g'oliblari bilan suhbatni o'qing.</p>
</article>
```
