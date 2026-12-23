---
title: Formalarni bezash
part: komponentlar
summary: Maydonlarni turi bo'yicha tanlash; width, padding, margin, box-sizing; chegara, faqat pastki chiziq, rangli maydon; :focus holati; ikonkali maydon; textarea (resize); select; tugmalar; checkbox va radio uchun accent-color; moslashuvchan forma
minutes: 30
w3s: css_forms css_form_inputs css_form_focus css_form_elements
---

Brauzerning standart forma ko'rinishi oddiy va har brauzerda biroz boshqacha. CSS bilan maydonlarni katta, aniq va chiroyli qilish mumkin — foydalanuvchi qayerga nima yozishni darhol tushunadi, xato qilish ehtimoli kamayadi.

## Qoidalar

1. Maydonlarni turi bo'yicha tanlang: `input[type="text"]`, `input[type="email"]`, `textarea`, `select` (atribut selektorlari — 25-dars).
2. To'liq kenglikdagi maydon: `width: 100%` va `box-sizing: border-box` — aks holda padding tufayli maydon konteynerdan chiqib ketadi.
3. Maydonga `padding` bering — matn chegaraga yopishmaydi, maydon kattaroq va bosish oson.
4. `:focus` holatida maydonni aniq ajratib ko'rsating (chegara rangi yoki outline). Fokusni butunlay olib tashlamang.
5. `textarea` ning o'lchamini foydalanuvchi o'zgartira oladi; `resize: vertical` — faqat balandlik, `resize: none` — o'zgartirib bo'lmaydi.
6. Tugmalarga `cursor: pointer` va hover holatini bering.
7. Checkbox va radio rangini `accent-color` bilan o'zgartiring — bu eng oddiy va to'g'ri usul.

## Maydon o'lchami va chegarasi

```html
<style>
  .f { max-width: 320px; font-family: Arial; }
  .f input { width: 100%; box-sizing: border-box; padding: 10px 12px; margin: 6px 0 12px; font-size: 15px; }
  .a { border: 2px solid #94a3b8; border-radius: 6px; }
  .b { border: none; border-bottom: 2px solid #2563eb; background: transparent; }
  .c { border: none; border-radius: 8px; background: #e0f2fe; color: #0c4a6e; }
</style>
<form class="f">
  <label for="a">Oddiy chegara</label>
  <input id="a" class="a" type="text" placeholder="Ism">
  <label for="b">Faqat pastki chiziq</label>
  <input id="b" class="b" type="text" placeholder="Familiya">
  <label for="c">Rangli, chegarasiz</label>
  <input id="c" class="c" type="text" placeholder="Shahar">
</form>
```

* `width: 100%` + `border-box` — hamma maydon konteyner kengligida, chetdan chiqmaydi;
* uch xil uslub: to'liq chegara, faqat pastki chiziq (material dizayn), rangli fon;
* `font-size: 15px` — maydondagi matn ham o'qishga qulay bo'ladi (telefonda 16px dan kichik shriftli maydon bosilganda sahifa kattalashib ketishi mumkin).

## Fokus va ikonkali maydon

```html
<style>
  .fk input { width: 100%; box-sizing: border-box; padding: 10px; margin: 6px 0; border: 2px solid #cbd5e1; border-radius: 6px; font-size: 15px; }
  .fk input:focus { border-color: #2563eb; outline: 3px solid #bfdbfe; }
  .qidiruv { position: relative; }
  .qidiruv input { padding-left: 38px; }
  .qidiruv::before { content: "🔍"; position: absolute; left: 12px; top: 50%; transform: translateY(-50%); }
  .kengayuvchi { width: 140px !important; transition: width 0.3s; }
  .kengayuvchi:focus { width: 100% !important; }
</style>
<form class="fk" style="max-width: 320px;">
  <input type="email" placeholder="Fokusda ko'k chegara va och ko'k halqa">
  <div class="qidiruv"><input type="search" placeholder="Qidirish"></div>
  <input class="kengayuvchi" type="text" placeholder="Bosing — kengayadi">
</form>
```

* `:focus` — maydon tanlanganda chegara ko'k bo'ladi va atrofida yumshoq halqa paydo bo'ladi;
* ikonkali maydon: ikonka `::before` bilan absolute qo'yilgan, maydonga chapdan katta padding berilgan — matn ikonka ustiga tushmaydi;
* oxirgi maydon fokusda kengayadi (`transition` — 39-dars). `!important` faqat oldingi `width: 100%` qoidasini bosib o'tish uchun (29-dars).

## textarea, select va tugmalar

```html
<style>
  .boshqa { max-width: 320px; font-family: Arial; }
  .boshqa textarea, .boshqa select { width: 100%; box-sizing: border-box; padding: 10px; margin: 6px 0 12px;
                                      border: 2px solid #cbd5e1; border-radius: 6px; font: inherit; }
  .boshqa textarea { height: 90px; resize: vertical; }
  .boshqa select { background: #f8fafc; }
  .tugma { padding: 10px 20px; border: none; border-radius: 6px; background: #16a34a; color: white; font-size: 15px; cursor: pointer; }
  .tugma:hover { background: #15803d; }
  .tugma.ikkinchi { background: #e2e8f0; color: #0f172a; }
</style>
<form class="boshqa">
  <label for="s">Sinf</label>
  <select id="s"><option>7-A</option><option>7-B</option><option>8-A</option></select>
  <label for="x">Xabar</label>
  <textarea id="x" placeholder="Faqat pastga cho'zish mumkin"></textarea>
  <button class="tugma" type="submit">Yuborish</button>
  <button class="tugma ikkinchi" type="reset">Tozalash</button>
</form>
```

* `font: inherit` — `textarea` va `select` standartda boshqa shriftda chiqadi, bu ularni sahifa shriftiga tenglashtiradi;
* `resize: vertical` — o'ng pastki burchakdan faqat balandlikni o'zgartirish mumkin;
* `cursor: pointer` — tugma ustida qo'l belgisi, bosish mumkinligini ko'rsatadi.

### Checkbox va radio

```html
<style>
  .tanlov { font-family: Arial; accent-color: #7c3aed; }
  .tanlov label { display: block; padding: 4px 0; }
  .tanlov input { width: 18px; height: 18px; vertical-align: middle; margin-right: 6px; }
</style>
<div class="tanlov">
  <label><input type="checkbox" checked> Yangiliklarni olish</label>
  <label><input type="checkbox"> SMS xabarlar</label>
  <label><input type="radio" name="t" checked> O'zbekcha</label>
  <label><input type="radio" name="t"> Ruscha</label>
</div>
```

`accent-color` belgilangan checkbox va radio rangini o'zgartiradi. U ota-elementga berilsa, ichidagi hammasiga ta'sir qiladi.

## Moslashuvchan forma

Natija oynasini toraytirib ko'ring:

```html
<style>
  * { box-sizing: border-box; }
  .rf { max-width: 520px; font-family: Arial; }
  .rf .qator { display: flex; align-items: center; margin-bottom: 10px; }
  .rf label { width: 30%; padding-right: 10px; }
  .rf input, .rf textarea { width: 70%; padding: 8px; border: 1px solid #cbd5e1; border-radius: 6px; font: inherit; }
  @media (max-width: 480px) {
    .rf .qator { display: block; }
    .rf label, .rf input, .rf textarea { width: 100%; }
  }
</style>
<form class="rf">
  <div class="qator"><label for="r1">Ism</label><input id="r1" type="text"></div>
  <div class="qator"><label for="r2">Email</label><input id="r2" type="email"></div>
  <div class="qator"><label for="r3">Izoh</label><textarea id="r3"></textarea></div>
</form>
```

Keng oynada yozuv chapda (30%), maydon o'ngda (70%); 480px dan tor oynada ular ustma-ust turadi.

## Nima qilish kerak

1. Har maydonga `label` bog'lang (`for` va `id`) — yozuv bosilganda ham maydon tanlanadi.
2. CSS boshida `* { box-sizing: border-box; }` yozing va maydonlarga `width: 100%` bering.
3. Har maydonga aniq `:focus` uslubini bering.
4. `textarea` ga `resize: vertical` va `font: inherit` qo'shing.
5. Formani telefonda (tor oynada) to'ldirib ko'ring: maydonlar va tugmalar barmoq bilan bosishga yetarlicha katta bo'lsin.

## O'zingizni tekshiring

```quiz
? `width: 100%; padding: 10px;` maydon konteynerdan chiqib ketmoqda. Nima qo'shish kerak?
- `margin: 0;`
+ `box-sizing: border-box;`
- `display: block;`
- `overflow: hidden;`

? `textarea` ning faqat balandligini o'zgartirishga ruxsat berish uchun?
- `resize: none;`
- `resize: horizontal;`
+ `resize: vertical;`
- `height: auto;`

? Maydon tanlangan paytdagi uslub qaysi psevdo-klass bilan yoziladi?
- `:hover`
+ `:focus`
- `:checked`
- `:active`

? Checkbox rangini o'zgartirishning eng oddiy usuli?
- `color: red;`
- `background: red;`
+ `accent-color: red;`
- `border-color: red;`

? `textarea` va `select` ni sahifa shriftiga tenglashtirish uchun?
- `font-family: default;`
+ `font: inherit;`
- `text-transform: none;`
- `font-size: 100%;`
```

## Topshiriqlar

### 1. Ikki maydonli forma · Oson

Login va parol maydonlari bor forma yozing: maydonlar to'liq kenglikda (konteyner 280px), padding 10px, 1px kulrang chegara, 6px yumaloq, orasida 10px.

```solution html
<style>
  form { width: 280px; }
  input { width: 100%; box-sizing: border-box; padding: 10px; margin-bottom: 10px; border: 1px solid #cbd5e1; border-radius: 6px; }
</style>
<form>
  <input type="text" placeholder="Login">
  <input type="password" placeholder="Parol">
</form>
```

### 2. Pastki chiziqli maydon · Oson

Chegarasiz, faqat 2px pastki chiziqli maydon yozing. Fokusda chiziq yashil bo'lsin va outline chiqmasin (chiziq rangining o'zgarishi fokusni ko'rsatib turadi).

```solution html
<style>
  input { border: none; border-bottom: 2px solid #94a3b8; padding: 8px 2px; font-size: 16px; }
  input:focus { border-bottom-color: #16a34a; outline: none; }
</style>
<input type="text" placeholder="Ismingiz">
```

### 3. Fikr-mulohaza formasi · O'rtacha

Ism (`input`), sinf (`select`, 3 variant) va xabar (`textarea`) maydonlari va «Yuborish» tugmasi bor forma yozing. Hammasi to'liq kenglikda (max 360px), bir xil shrift (`font: inherit`), textarea faqat vertikal cho'ziladi, tugma ko'k va hover'da to'qroq.

```solution html
<style>
  form { max-width: 360px; font-family: Arial; }
  input, select, textarea { width: 100%; box-sizing: border-box; padding: 10px; margin: 4px 0 12px; border: 1px solid #cbd5e1; border-radius: 6px; font: inherit; }
  textarea { height: 100px; resize: vertical; }
  button { padding: 10px 20px; border: none; border-radius: 6px; background: #2563eb; color: white; cursor: pointer; font: inherit; }
  button:hover { background: #1d4ed8; }
</style>
<form>
  <label for="ism">Ism</label>
  <input id="ism" type="text">
  <label for="sinf">Sinf</label>
  <select id="sinf"><option>7-A</option><option>7-B</option><option>8-A</option></select>
  <label for="xabar">Xabar</label>
  <textarea id="xabar"></textarea>
  <button type="submit">Yuborish</button>
</form>
```

### 4. Ikonkali qidiruv · O'rtacha

Qidiruv maydoni yasang: chap tomonda «🔍» ikonkasi (`::before`, absolute), maydon to'liq kenglikda (max 300px), chapdan 36px padding, 999px yumaloq burchak, fokusda ko'k chegara.

```solution html
<style>
  .qidiruv { position: relative; max-width: 300px; }
  .qidiruv::before { content: "🔍"; position: absolute; left: 12px; top: 50%; transform: translateY(-50%); }
  .qidiruv input { width: 100%; box-sizing: border-box; padding: 10px 14px 10px 36px; border: 1px solid #cbd5e1; border-radius: 999px; }
  .qidiruv input:focus { border-color: #2563eb; outline: 2px solid #bfdbfe; }
</style>
<div class="qidiruv">
  <input type="search" placeholder="Darslarni qidirish" aria-label="Qidirish">
</div>
```

### 5. Ro'yxatdan o'tish kartasi · Qiyin

Ro'yxatdan o'tish formasini karta ko'rinishida yasang: oq karta (max 340px, markazda, padding 24px, soya, 12px yumaloq), sarlavha, ism, email va parol maydonlari (fokusda ko'k halqa, `:invalid` bo'lsa va maydon bo'sh bo'lmasa qizil chegara — `:not(:placeholder-shown):invalid`), «Shartlarga roziman» checkbox (`accent-color` yashil) va to'liq kenglikdagi yashil tugma.

```solution html
<style>
  body { background: #f1f5f9; font-family: Arial; }
  .karta { max-width: 340px; margin: 20px auto; padding: 24px; background: white; border-radius: 12px; box-shadow: 0 6px 20px rgba(0, 0, 0, 0.08); box-sizing: border-box; }
  .karta h2 { margin: 0 0 16px; }
  .karta input:not([type="checkbox"]) { width: 100%; box-sizing: border-box; padding: 10px; margin: 4px 0 12px; border: 1px solid #cbd5e1; border-radius: 6px; font: inherit; }
  .karta input:focus { border-color: #2563eb; outline: 3px solid #bfdbfe; }
  .karta input:not(:placeholder-shown):invalid { border-color: #dc2626; }
  .karta .rozilik { display: block; margin-bottom: 14px; accent-color: #16a34a; }
  .karta button { width: 100%; padding: 12px; border: none; border-radius: 6px; background: #16a34a; color: white; font: inherit; cursor: pointer; }
  .karta button:hover { background: #15803d; }
</style>
<form class="karta">
  <h2>Ro'yxatdan o'tish</h2>
  <label for="i">Ism</label>
  <input id="i" type="text" placeholder="Aziza" required>
  <label for="e">Email</label>
  <input id="e" type="email" placeholder="aziza@example.uz" required>
  <label for="p">Parol</label>
  <input id="p" type="password" placeholder="Kamida 8 belgi" minlength="8" required>
  <label class="rozilik"><input type="checkbox" required> Shartlarga roziman</label>
  <button type="submit">Ro'yxatdan o'tish</button>
</form>
```
