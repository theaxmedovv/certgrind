---
title: Havolalar va ro'yxatlarni bezash
part: matn
summary: Havola holatlari — a:link, a:visited, a:hover, a:active va ularning tartibi; havolaga matn bezagi va fon; havolani tugma qilish; list-style-type, list-style-image, list-style-position; marker rangini o'zgartirish; ro'yxat paddingini olib tashlash; list-style qisqa yozuvi
minutes: 25
w3s: css_link css_link_buttons css_list
---

Havolalar va ro'yxatlar — saytdagi eng ko'p uchraydigan elementlar: menyu, maqola ichidagi havolalar, mundarija, mahsulot xususiyatlari. Brauzer ularni standart ko'rinishda chiqaradi (ko'k chizilgan havola, qora nuqtali ro'yxat), CSS bilan esa butunlay boshqacha qilish mumkin.

## Qoidalar

1. Havolaning to'rt holati bor: `a:link` (hali bosilmagan), `a:visited` (oldin ochilgan), `a:hover` (sichqoncha ustida), `a:active` (bosilayotgan payt).
2. Tartib muhim: `:hover` doim `:link` va `:visited` dan **keyin**, `:active` esa `:hover` dan **keyin** yoziladi (eslab qolish uchun: **L**o**V**e **HA**te).
3. Havolaga ham oddiy matn xususiyatlari beriladi: `color`, `text-decoration`, `background-color`, `padding`.
4. Havolani tugmaga aylantirish uchun: fon, padding, `text-decoration: none`, `display: inline-block` va `border-radius`.
5. `list-style-type` — marker turi: `disc`, `circle`, `square`, `decimal`, `lower-alpha`, `upper-roman`, `none` va boshqalar.
6. `list-style-position` — marker ro'yxat qutisining ichidami (`inside`) yoki tashqarisidami (`outside`, standart).
7. Ro'yxatning standart chekinishi bor: menyu yasashda `list-style: none; margin: 0; padding: 0;` yoziladi.

## Havola holatlari

```html
<style>
  a:link { color: #2563eb; }
  a:visited { color: #7c3aed; }
  a:hover { color: #dc2626; text-decoration: underline wavy; }
  a:active { color: #f59e0b; }
</style>
<p>
  <a href="https://www.w3schools.com/css/" target="_blank">W3Schools CSS</a> —
  ustiga sichqonchani olib keling, keyin bosib turing.
</p>
<p><a href="#yangi-joy">Hali ochilmagan havola</a></p>
```

* oddiy holatda havola ko'k, oldin ochilgan bo'lsa binafsha;
* sichqoncha ustiga kelganda qizil va to'lqinli chiziqli bo'ladi;
* bosilib turgan paytda — to'q sariq.

Agar `a:hover` ni `a:link` dan oldin yozsangiz, `a:link` qoidasi uni bosib ketadi va hover ishlamay qoladi.

### Bezak va fon

```html
<style>
  .menyu a { text-decoration: none; color: #0f172a; padding: 4px 8px; }
  .menyu a:hover { background-color: #fde68a; }
  .chiziq { color: #0369a1; text-decoration: none; border-bottom: 2px solid transparent; }
  .chiziq:hover { border-bottom-color: #0369a1; }
</style>
<p class="menyu"><a href="#">Bosh sahifa</a><a href="#">Yangiliklar</a><a href="#">Aloqa</a></p>
<p>Maqola ichida <a class="chiziq" href="#">pastdan chiziq chiqadigan havola</a> bor.</p>
```

* menyudagi havolalarda chiziq yo'q, hover'da fon rangi paydo bo'ladi;
* ikkinchi misolda chiziq o'rniga shaffof chegara bor, hover'da u rangli bo'ladi — chegara oldindan turgani uchun matn surilmaydi.

## Havola — tugma

```html
<style>
  .tugma {
    display: inline-block;
    padding: 10px 22px;
    background-color: #16a34a;
    color: white;
    text-decoration: none;
    border-radius: 8px;
    font-family: Arial;
  }
  .tugma:hover { background-color: #15803d; }
  .tugma:active { background-color: #166534; }
  .chegarali { background-color: white; color: #16a34a; border: 2px solid #16a34a; }
  .chegarali:hover { background-color: #16a34a; color: white; }
</style>
<a class="tugma" href="#">Ro'yxatdan o'tish</a>
<a class="tugma chegarali" href="#">Batafsil</a>
```

* `display: inline-block` — havolaga padding va kenglik to'liq ishlashi uchun kerak (qator ichidagi elementda vertikal padding qo'shni qatorlarga chiqib ketadi);
* havola tugmaga o'xshasa ham, u boshqa sahifaga o'tkazadi. Forma yuborish yoki sahifada amal bajarish uchun `<button>` ishlating.

## Ro'yxat markerlari

```html
<style>
  ul, ol { margin: 4px 0 10px; }
</style>
<ul style="list-style-type: circle;"><li>circle</li><li>bo'sh doira</li></ul>
<ul style="list-style-type: square;"><li>square</li><li>kvadrat</li></ul>
<ol style="list-style-type: upper-roman;"><li>upper-roman</li><li>rim raqamlari</li></ol>
<ol style="list-style-type: lower-alpha;"><li>lower-alpha</li><li>kichik lotin harflari</li></ol>
<ul style="list-style-type: none;"><li>none — markersiz</li><li>menyular uchun</li></ul>
```

### Marker joyi va rangi

```html
<style>
  ul { width: 260px; background: #f1f5f9; }
  li { background: #dbeafe; margin: 3px 0; }
  .ichida { list-style-position: inside; }
  .rangli li::marker { color: #dc2626; font-size: 1.3em; }
</style>
<ul><li>outside — marker ko'k fondan tashqarida turadi, uzun matn esa marker ostiga o'tmaydi</li></ul>
<ul class="ichida"><li>inside — marker matn ichida, uzun matnning ikkinchi qatori marker ostidan boshlanadi</li></ul>
<ul class="rangli"><li>::marker bilan qizil marker</li><li>matn rangi o'zgarmaydi</li></ul>
```

* ko'k fon `li` ning o'zi: `outside` da marker undan tashqarida, `inside` da ichida;
* `::marker` — faqat markerni tanlaydigan psevdo-element (21-darsda batafsil).

### Rasm marker va qisqa yozuv

```html
<style>
  .olma { list-style-image: url("/static/img/frontend/olma.svg"); }
  .qisqa { list-style: square inside; }
  .toza { list-style: none; margin: 0; padding: 0; }
  .toza li { padding: 6px 10px; border-bottom: 1px solid #e2e8f0; }
</style>
<ul class="olma"><li>Rasm marker — o'lchami rasmning o'ziniki</li></ul>
<ul class="qisqa"><li>list-style: square inside</li></ul>
<ul class="toza"><li>Markersiz</li><li>Chekinishsiz</li><li>Qatorlar chiziq bilan ajratilgan</li></ul>
```

* `list-style-image` rasmni haqiqiy o'lchamida chiqaradi va uni o'zgartirib bo'lmaydi — kichik rasm kerak bo'lsa, `::marker` yoki `::before` (21-dars) ishlatiladi;
* qisqa yozuv tartibi: turi, joyi, rasmi — `list-style: square inside url("belgi.svg");`;
* `ul` ning standart chap paddingi taxminan 40px — `padding: 0` uni olib tashlaydi.

## Nima qilish kerak

1. Havola holatlarini doim L-V-H-A tartibida yozing.
2. Havoladan chiziqni olib tashlasangiz, hover'da boshqa belgi (rang, fon yoki chegara) bering.
3. Menyu ro'yxatlarida `list-style: none; margin: 0; padding: 0;` dan boshlang.
4. Mahsulot xususiyatlari ro'yxatida `::marker` bilan marker rangini sayt rangiga moslang.
5. Tugmaga o'xshash havolalar uchun bitta umumiy `.tugma` class yozing va hamma joyda shuni ishlating.

## O'zingizni tekshiring

```quiz
? Sichqoncha havola ustiga kelgandagi holat?
- `a:active`
- `a:visited`
+ `a:hover`
- `a:focus-within`

? Havola holatlarining to'g'ri tartibi?
- hover, link, visited, active
+ link, visited, hover, active
- active, hover, visited, link
- link, hover, active, visited

? Raqamli ro'yxatda rim raqamlari uchun?
- `list-style-type: roman;`
+ `list-style-type: upper-roman;`
- `list-style-type: decimal;`
- `list-style-position: roman;`

? Ro'yxatning standart chekinishini olib tashlash uchun?
- `list-style: none;`
+ `padding: 0; margin: 0;`
- `list-style-position: inside;`
- `text-indent: 0;`

? Havolaga vertikal padding to'liq ishlashi uchun odatda nima beriladi?
- `display: inline;`
+ `display: inline-block;`
- `text-decoration: none;`
- `position: relative;`

? `li::marker { color: red; }` nima qiladi?
- Butun `li` matnini qizil qiladi
+ Faqat marker (nuqta yoki raqam) ni qizil qiladi
- Ro'yxat chegarasini qizil qiladi
- Hech narsa
```

## Topshiriqlar

### 1. Rangli havolalar · Oson

Havola holatlarini yozing: oddiy — yashil, ochilgan — kulrang, hover — to'q sariq va ostida chiziq, bosilganda — qizil. Oddiy holatda chiziq bo'lmasin.

```solution html
<style>
  a:link { color: green; text-decoration: none; }
  a:visited { color: gray; text-decoration: none; }
  a:hover { color: darkorange; text-decoration: underline; }
  a:active { color: red; }
</style>
<p><a href="#bolim">Bo'limga o'tish</a></p>
```

### 2. Kvadrat markerli ro'yxat · Oson

Uchta mevadan iborat ro'yxat yozing: markerlari kvadrat, markerlar ichkarida, ro'yxat foni `#fef3c7`.

```solution html
<style>
  ul { list-style: square inside; background: #fef3c7; padding: 10px; }
</style>
<ul>
  <li>Olma</li>
  <li>Nok</li>
  <li>Uzum</li>
</ul>
```

### 3. Ikki xil tugma · O'rtacha

Ikkita havola-tugma yozing: «Sotib olish» — to'q ko'k fon, oq matn; «Savatchaga» — oq fon, 2px to'q ko'k chegara, to'q ko'k matn. Hover'da birinchisining foni ochroq, ikkinchisi esa to'q ko'k fon va oq matn bo'lsin.

```solution html
<style>
  .t { display: inline-block; padding: 10px 20px; border-radius: 6px; text-decoration: none; font-family: Arial; border: 2px solid #1e3a8a; }
  .asosiy { background: #1e3a8a; color: white; }
  .asosiy:hover { background: #2563eb; border-color: #2563eb; }
  .ikkinchi { background: white; color: #1e3a8a; }
  .ikkinchi:hover { background: #1e3a8a; color: white; }
</style>
<a class="t asosiy" href="#">Sotib olish</a>
<a class="t ikkinchi" href="#">Savatchaga</a>
```

### 4. Mundarija · O'rtacha

Raqamli ro'yxat ko'rinishida mundarija yozing: raqamlar `decimal-leading-zero` (01, 02, ...), raqamlar ko'k va qalin (`::marker`), havolalar qora va chiziqsiz, hover'da ko'k.

```solution html
<style>
  ol { list-style-type: decimal-leading-zero; }
  li::marker { color: #2563eb; font-weight: bold; }
  ol a { color: #0f172a; text-decoration: none; }
  ol a:hover { color: #2563eb; }
</style>
<ol>
  <li><a href="#kirish">Kirish</a></li>
  <li><a href="#qoidalar">Qoidalar</a></li>
  <li><a href="#misollar">Misollar</a></li>
  <li><a href="#xulosa">Xulosa</a></li>
</ol>
```

### 5. Sozlamalar ro'yxati · Qiyin

Telefon sozlamalariga o'xshash ro'yxat yasang: markersiz va chekinishsiz `ul`, kengligi 280px, oq fon, 1px chegara, 10px yumaloq burchak. Har `li` ichida butun qatorni egallaydigan havola: padding 12px 14px, qatorlar orasida 1px chiziq, hover'da fon `#f1f5f9`, o'ng tomonda «›» belgisi (havola ichida `span` bilan, `float: right` yoki flex).

```solution html
<style>
  .sozlama { list-style: none; margin: 0; padding: 0; width: 280px; background: white;
             border: 1px solid #e2e8f0; border-radius: 10px; overflow: hidden; font-family: Arial; }
  .sozlama li { border-bottom: 1px solid #e2e8f0; }
  .sozlama li:last-child { border-bottom: none; }
  .sozlama a { display: flex; justify-content: space-between; padding: 12px 14px; color: #0f172a; text-decoration: none; }
  .sozlama a:hover { background: #f1f5f9; }
  .sozlama span { color: #94a3b8; }
</style>
<ul class="sozlama">
  <li><a href="#">Wi-Fi <span>›</span></a></li>
  <li><a href="#">Bluetooth <span>›</span></a></li>
  <li><a href="#">Ekran <span>›</span></a></li>
  <li><a href="#">Ovoz <span>›</span></a></li>
</ul>
```
