---
title: Ro'yxatlar
part: kontent
summary: Tartibsiz ro'yxat ul va list-style-type; tartibli ro'yxat ol, type va start; ichma-ich ro'yxatlar; gorizontal menyu; tavsif ro'yxati dl, dt, dd
minutes: 25
w3s: html_lists html_lists_unordered html_lists_ordered html_lists_other
---

Ro'yxat bir xil turdagi narsalarni birma-bir sanab beradi: xarid ro'yxati, bosqichlar, menyu bandlari. HTML'da uch xil ro'yxat bor: tartibsiz, tartibli va tavsif ro'yxati.

## Qoidalar

1. Tartibsiz ro'yxat — `<ul>` (oldida nuqta), tartibli ro'yxat — `<ol>` (oldida raqam). Har bir band — `<li>`.
2. `<ul>` va `<ol>` ichida to'g'ridan-to'g'ri faqat `<li>` bo'ladi. Matn, sarlavha va boshqa elementlar `<li>` ichiga yoziladi.
3. Tartib muhim bo'lsa (bosqichlar, reyting) — `<ol>`, muhim bo'lmasa (masalliqlar) — `<ul>`.
4. Ichma-ich ro'yxat `<li>` ichida yoziladi: avval band matni, keyin ichki `<ul>` yoki `<ol>`.
5. Belgi turini CSS `list-style-type` o'zgartiradi; `<ol>` da raqam turi `type`, boshlanish raqami `start` atributi bilan beriladi.
6. Atama va uning izohi uchun tavsif ro'yxati: `<dl>`, atama `<dt>`, izoh `<dd>`.

## Tartibsiz ro'yxat: ul

```html
<ul>
  <li>Non</li>
  <li>Sut</li>
  <li>Tuxum</li>
</ul>
```

Belgi turi `list-style-type` bilan o'zgaradi:

| Qiymat | Belgi |
|---|---|
| `disc` | To'la doira ● (odatiy) |
| `circle` | Bo'sh doira ○ |
| `square` | Kvadrat ■ |
| `none` | Belgisiz |

```html
<ul style="list-style-type: square;">
  <li>Kvadrat belgili</li>
  <li>Ikkinchi band</li>
</ul>
<ul style="list-style-type: circle;">
  <li>Bo'sh doira belgili</li>
</ul>
<ul style="list-style-type: none;">
  <li>Belgisiz ro'yxat</li>
</ul>
```

## Tartibli ro'yxat: ol

```html
<ol>
  <li>Kompyuterni yoqing</li>
  <li>Brauzerni oching</li>
  <li>Sayt manzilini yozing</li>
</ol>
```

`type` atributi raqam turini belgilaydi:

| type | Ko'rinishi |
|---|---|
| `1` | 1, 2, 3 (odatiy) |
| `A` | A, B, C |
| `a` | a, b, c |
| `I` | I, II, III |
| `i` | i, ii, iii |

`start` — qaysi raqamdan boshlanishi; `reversed` — teskari tartibda sanash:

```html
<ol type="A">
  <li>Birinchi variant</li>
  <li>Ikkinchi variant</li>
</ol>
<ol type="I" start="4">
  <li>To'rtinchi bob</li>
  <li>Beshinchi bob</li>
</ol>
<ol reversed>
  <li>Uchinchi o'rin</li>
  <li>Ikkinchi o'rin</li>
  <li>Birinchi o'rin</li>
</ol>
```

## Ichma-ich ro'yxatlar

Ichki ro'yxat tashqi ro'yxatning `<li>` ichida, band matnidan keyin yoziladi:

```html
<ul>
  <li>Mevalar
    <ul>
      <li>Olma</li>
      <li>Nok</li>
    </ul>
  </li>
  <li>Sabzavotlar
    <ol>
      <li>Kartoshka</li>
      <li>Sabzi</li>
    </ol>
  </li>
</ul>
```

E'tibor bering: `</li>` ichki ro'yxat yopilgandan **keyin** yoziladi.

## Ro'yxatdan menyu

Saytlardagi menyular ko'pincha `<ul>` bilan yoziladi va CSS bilan gorizontal qilinadi:

```html
<style>
  ul.menyu {
    list-style-type: none;
    margin: 0;
    padding: 0;
    background-color: #333;
    overflow: hidden;
  }
  ul.menyu li {
    float: left;
  }
  ul.menyu li a {
    display: block;
    color: white;
    padding: 14px 16px;
    text-decoration: none;
  }
  ul.menyu li a:hover {
    background-color: #111;
  }
</style>
<ul class="menyu">
  <li><a href="#bosh">Bosh sahifa</a></li>
  <li><a href="#yangilik">Yangiliklar</a></li>
  <li><a href="#aloqa">Aloqa</a></li>
</ul>
```

* `list-style-type: none` — belgilarni olib tashlaydi;
* `margin: 0; padding: 0` — brauzerning odatiy chekinishlarini olib tashlaydi;
* `float: left` — bandlarni bir qatorga tizadi;
* `overflow: hidden` — suzuvchi bandlar fonni yo'qotmasligi uchun;
* `display: block` — havolaning butun maydoni bosiladigan bo'ladi.

## Tavsif ro'yxati: dl, dt, dd

Atamalar va ularning izohi uchun:

```html
<dl>
  <dt>HTML</dt>
  <dd>Sahifa tuzilishini yozadigan til.</dd>
  <dt>CSS</dt>
  <dd>Sahifa ko'rinishini belgilaydigan til.</dd>
</dl>
```

* `<dl>` — tavsif ro'yxati;
* `<dt>` — atama;
* `<dd>` — atamaning izohi (chapdan surilib ko'rsatiladi).

## Nima qilish kerak

1. Saytingizga «Qiziqishlarim» bo'limini `<ul>` bilan qo'shing.
2. «Kun tartibim» bo'limini `<ol>` bilan yozing.
3. Bitta bandga ichma-ich ro'yxat qo'shing.
4. Sahifa tepasiga `<ul>` dan gorizontal menyu yasang.
5. «Lug'at» bo'limida 3 ta atamani `<dl>` bilan izohlang.

## O'zingizni tekshiring

```quiz
? Tartibli (raqamli) ro'yxat qaysi teg?
- `<ul>`
+ `<ol>`
- `<li>`
- `<dl>`

? Ro'yxat bandi qaysi teg bilan yoziladi?
+ `<li>`
- `<item>`
- `<dt>`
- `<td>`

? Ro'yxat A, B, C bilan sanalishi uchun?
- `<ol start="A">`
+ `<ol type="A">`
- `<ul type="A">`
- `<ol style="A">`

? Ro'yxat belgilarini olib tashlash uchun?
- `list-style-type: disc;`
+ `list-style-type: none;`
- `display: none;`
- `marker: off;`

? Ichki ro'yxat qayerda yoziladi?
- `</li>` dan keyin
+ Tashqi `<li>` ichida, band matnidan keyin
- `<ul>` dan oldin
- Alohida `<body>` da

? Tavsif ro'yxatida atama qaysi teg?
- `<dd>`
+ `<dt>`
- `<dl>`
- `<li>`
```

## Topshiriqlar

### 1. Xarid ro'yxati · Oson

5 ta mahsulotdan iborat tartibsiz ro'yxat yozing, belgisi kvadrat bo'lsin.

```solution html
<ul style="list-style-type: square;">
  <li>Non</li>
  <li>Sut</li>
  <li>Guruch</li>
  <li>Olma</li>
  <li>Choy</li>
</ul>
```

### 2. Test variantlari · Oson

Savol yozing va uning 4 ta javob variantini A, B, C, D harflari bilan sanalgan ro'yxatda bering.

```solution html
<p>O'zbekistonning poytaxti qaysi shahar?</p>
<ol type="A">
  <li>Samarqand</li>
  <li>Toshkent</li>
  <li>Buxoro</li>
  <li>Xiva</li>
</ol>
```

### 3. Kitob mundarijasi · O'rtacha

Kitob mundarijasini yozing: 3 ta bob, rim raqamlari bilan (`type="I"`). Har bir bob ichida 2 tadan bo'lim — oddiy raqamlar bilan.

```solution html
<ol type="I">
  <li>Kirish
    <ol>
      <li>Kitob haqida</li>
      <li>Muallif haqida</li>
    </ol>
  </li>
  <li>Asosiy qism
    <ol>
      <li>Voqealar boshlanishi</li>
      <li>Voqealar rivoji</li>
    </ol>
  </li>
  <li>Xulosa
    <ol>
      <li>Natija</li>
      <li>Muallifning fikri</li>
    </ol>
  </li>
</ol>
```

### 4. Lug'at · O'rtacha

Kompyuter atamalari lug'atini `<dl>` bilan yozing: kamida 4 ta atama. Atamalarni CSS bilan qalin va ko'k (`#1d4ed8`) qiling, izohlar orasida 8px pastki bo'shliq (`margin-bottom`) bo'lsin.

```solution html
<style>
  dt { font-weight: bold; color: #1d4ed8; }
  dd { margin-bottom: 8px; }
</style>
<dl>
  <dt>Brauzer</dt>
  <dd>Veb sahifalarni ochadigan dastur.</dd>
  <dt>Server</dt>
  <dd>Saytlar saqlanadigan va ularni yuboradigan kompyuter.</dd>
  <dt>URL</dt>
  <dd>Sahifaning manzili.</dd>
  <dt>Teg</dt>
  <dd>HTML elementini belgilaydigan yozuv, masalan &lt;p&gt;.</dd>
</dl>
```

### 5. Sayt menyusi · Qiyin

`<ul>` dan gorizontal menyu yasang:

* 4 ta band: «Bosh sahifa», «Darslar», «Testlar», «Aloqa» — har biri havola;
* belgilar yo'q, menyu foni `#0f172a`, havolalar oq, padding `12px 18px`;
* sichqoncha ustidagi havola foni `#2563eb`;
* «Darslar» bandi faol: `class="faol"` va foni doim `#1d4ed8`.

```solution html
<style>
  ul.menyu { list-style-type: none; margin: 0; padding: 0; background-color: #0f172a; overflow: hidden; }
  ul.menyu li { float: left; }
  ul.menyu li a { display: block; color: white; padding: 12px 18px; text-decoration: none; }
  ul.menyu li a:hover { background-color: #2563eb; }
  ul.menyu li a.faol { background-color: #1d4ed8; }
</style>
<ul class="menyu">
  <li><a href="#bosh">Bosh sahifa</a></li>
  <li><a href="#darslar" class="faol">Darslar</a></li>
  <li><a href="#testlar">Testlar</a></li>
  <li><a href="#aloqa">Aloqa</a></li>
</ul>
```
