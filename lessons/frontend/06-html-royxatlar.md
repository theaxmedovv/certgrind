---
title: Ro'yxatlar
part: html-asoslari
summary: Tartibsiz (ul) va tartibli (ol) ro'yxatlar, li, start va reversed, ichma-ich ro'yxatlar, ta'riflar ro'yxati (dl), menyu
minutes: 20
---

Xarid ro'yxati, retsept bosqichlari, eng yaxshi o'yinlar reytingi, sayt menyusi — bularning hammasi **ro'yxat**. HTML'da ro'yxatning uch turi bor va ular sahifalarda juda ko'p uchraydi: hatto deyarli har bir saytning yuqoridagi menyusi ham aslida ro'yxat.

## Qoidalar

1. Tartibsiz (belgili) ro'yxat — `<ul>`, tartibli (raqamli) ro'yxat — `<ol>`. Har bir band — `<li>`.
2. `<ul>` va `<ol>` ning bevosita ichida **faqat** `<li>` bo'ladi. Matn, sarlavha yoki rasm `<li>` ning ichiga yoziladi.
3. Tartib muhim bo'lsa (qadamlar, reyting) — `<ol>`, muhim bo'lmasa (xarid ro'yxati) — `<ul>`.
4. Ichki ro'yxat ota `<li>` ning **ichiga**, uning `</li>` yopilishidan oldin yoziladi.
5. `<ol>` ning atributlari: `start="5"` — 5 dan boshlash, `reversed` — teskari sanash, `type="a"` — harflar bilan.
6. Atama va uning izohi uchun ta'riflar ro'yxati: `<dl>`, ichida `<dt>` (atama) va `<dd>` (izoh).
7. Sayt menyusi — havolalardan iborat ro'yxat: `<nav>` ichida `<ul>`, har bir `<li>` da bitta `<a>`.
8. Markerlarning (nuqta, raqam) ko'rinishi HTML bilan emas, keyinroq CSS bilan o'zgartiriladi.

## Tartibsiz ro'yxat: ul

`ul` — *unordered list* (tartiblanmagan ro'yxat), `li` — *list item* (ro'yxat bandi). Brauzer har bir band oldiga nuqta (marker) qo'yadi:

```html
<h3>Bozorlik ro'yxati</h3>
<ul>
  <li>Non</li>
  <li>Sut</li>
  <li>Olma — 1 kg</li>
  <li>Choy</li>
</ul>
```

Bandlarni almashtirib ko'ring — ma'no o'zgarmaydi. Demak, bu yerda `<ul>` to'g'ri tanlangan.

## Tartibli ro'yxat: ol

`ol` — *ordered list* (tartiblangan ro'yxat). Brauzer bandlarni o'zi raqamlaydi — raqamlarni qo'lda yozmaysiz:

```html
<h3>Choy damlash</h3>
<ol>
  <li>Suvni qaynating.</li>
  <li>Choynakni issiq suv bilan chayqang.</li>
  <li>Bir choy qoshiq choy soling.</li>
  <li>Qaynoq suv quyib, 5 daqiqa damlang.</li>
</ol>
```

Yangi qadam qo'shsangiz, keyingi raqamlar o'zi suriladi. `<ol>` atributlari bilan raqamlashni boshqarish mumkin:

```html
<p>Teskari sanoq (reyting):</p>
<ol reversed>
  <li>Bronza</li>
  <li>Kumush</li>
  <li>Oltin</li>
</ol>

<p>5 dan boshlab, rim raqamlari bilan:</p>
<ol start="5" type="I">
  <li>Beshinchi bob</li>
  <li>Oltinchi bob</li>
</ol>
```

| Atribut | Ma'nosi | Misol |
|---|---|---|
| `start` | Qaysi raqamdan boshlash | `start="5"` → 5, 6, 7 |
| `reversed` | Teskari tartibda | 3, 2, 1 |
| `type` | Raqamlar turi | `1` (standart), `a`, `A`, `i`, `I` |

## Ichma-ich ro'yxatlar

Bandning o'z kichik ro'yxati bo'lishi mumkin. Ichki ro'yxat `<li>` ning **ichida** yoziladi:

```html
<ul>
  <li>Mevalar
    <ul>
      <li>Olma</li>
      <li>Nok</li>
    </ul>
  </li>
  <li>Sabzavotlar
    <ul>
      <li>Sabzi</li>
      <li>Kartoshka</li>
    </ul>
  </li>
</ul>
```

E'tibor bering: «Mevalar» bandining `</li>` tegi ichki `</ul>` dan **keyin** keladi. Brauzer ichki ro'yxat markerlarini boshqacha (bo'sh doiracha) qilib ko'rsatadi.

## Ta'riflar ro'yxati: dl

Lug'at, savol-javob yoki «xususiyat — qiymat» juftlari uchun `<dl>` (*description list*) ishlatiladi:

```html
<dl>
  <dt>HTML</dt>
  <dd>Sahifa mazmuni va tuzilishini yozadigan til.</dd>
  <dt>CSS</dt>
  <dd>Sahifa ko'rinishini — rang, shrift, joylashuvni — belgilaydigan til.</dd>
  <dt>Brauzer</dt>
  <dd>Veb sahifalarni ochib ko'rsatadigan dastur: Chrome, Firefox, Edge.</dd>
</dl>
```

* `<dt>` — atama (*term*);
* `<dd>` — izoh (*description*), brauzer uni ichkariga surib ko'rsatadi.

## Menyu — bu ham ro'yxat

Saytning bosh menyusi aslida havolalar ro'yxati. Uni `<nav>` (navigatsiya) ichiga olish odat — 9-darsda bu teg haqida batafsil gaplashamiz:

```html
<nav>
  <ul>
    <li><a href="index.html">Bosh sahifa</a></li>
    <li><a href="darslar.html">Darslar</a></li>
    <li><a href="aloqa.html">Aloqa</a></li>
  </ul>
</nav>
```

Hozircha menyu oddiy ro'yxatga o'xshaydi. CSS darslarida markerlarni olib tashlab, bandlarni bir qatorga terib, chiroyli menyu yasaymiz.

## Nima qilish kerak

1. `royxatlar.html` faylini yarating va skeletni yozing.
2. Hafta oxiri rejangizni `<ul>` bilan yozing (kamida 4 band).
3. Sevimli taomingizni tayyorlash bosqichlarini `<ol>` bilan yozing.
4. Bitta bandning ichiga ichki ro'yxat qo'shing va `F12` → **Elements** da qaysi `<li>` ning ichida turganini tekshiring.
5. Sahifa boshiga `<nav>` ichida uchta havoladan iborat menyu qo'shing.
6. Kodni [validator.w3.org](https://validator.w3.org/#validate_by_input) da tekshiring: `<ul>` ichida `<li>` dan boshqa narsa qolmaganmi?

## O'zingizni tekshiring

```quiz
? Qadamlar ketma-ketligi (retsept) uchun qaysi ro'yxat mos?
- `<ul>`
+ `<ol>`
- `<dl>`
- `<li>`
> Tartib muhim bo'lsa — tartibli ro'yxat `<ol>`.

? `<ul>` ning bevosita ichida qaysi teg bo'lishi mumkin?
- `<p>`
+ `<li>`
- `<h3>`
- `<ul>`
> Ichki ro'yxat ham `<li>` ning ichiga yoziladi, `<ul>` ga to'g'ridan-to'g'ri emas.

? Bu ro'yxat ekranda qaysi raqamlar bilan chiqadi?
| <ol start="3">
|   <li>A</li>
|   <li>B</li>
| </ol>
- 1, 2
+ 3, 4
- 3, 2
- 0, 1

? Ichki ro'yxat qayerga yoziladi?
- `</li>` dan keyin, keyingi `<li>` dan oldin
+ Ota `<li>` ning ichiga, uning `</li>` tegidan oldin
- `<ul>` dan tashqariga
- Faqat alohida faylga

? Atama va uning izohi uchun qaysi teglar ishlatiladi?
- `<ul>` va `<li>`
- `<ol>` va `<li>`
+ `<dl>`, `<dt>` va `<dd>`
- `<table>` va `<td>`

? `<ol reversed>` uchta band bilan qanday raqamlanadi?
- 1, 2, 3
+ 3, 2, 1
- a, b, c
- I, II, III
```

## Topshiriqlar

### 1. Portfelim · Oson

Ertangi kunga portfelingizga soladigan narsalar ro'yxatini `<ul>` bilan yozing (kamida 5 band), ustiga `<h3>` sarlavha qo'ying.

```solution html
<h3>Ertaga portfelimga</h3>
<ul>
  <li>Matematika darsligi</li>
  <li>Ona tili daftari</li>
  <li>Qalamdon</li>
  <li>Chizg'ich</li>
  <li>Sport kiyimi</li>
</ul>
```

### 2. Top-3 · Oson

Eng sevimli uchta multfilmingiz reytingini yozing: ro'yxat **3** dan **1** gacha teskari sanalsin, eng yaxshisi oxirida bo'lsin.

```solution html
<h3>Eng sevimli multfilmlarim</h3>
<ol reversed>
  <li>Qirol sher</li>
  <li>Muzli yurak</li>
  <li>Toy Story</li>
</ol>
```

### 3. Fanlar daraxti · O'rtacha

Dars jadvalingizdagi fanlarni guruhlab, ichma-ich ro'yxat yasang: tashqi ro'yxat — tartibli (`<ol>`): «Aniq fanlar», «Tabiiy fanlar», «Tillar»; har birining ichida — tartibsiz ro'yxat bilan kamida ikkita fan.

```solution html
<ol>
  <li>Aniq fanlar
    <ul>
      <li>Matematika</li>
      <li>Informatika</li>
    </ul>
  </li>
  <li>Tabiiy fanlar
    <ul>
      <li>Biologiya</li>
      <li>Kimyo</li>
    </ul>
  </li>
  <li>Tillar
    <ul>
      <li>Ona tili</li>
      <li>Ingliz tili</li>
    </ul>
  </li>
</ol>
```

### 4. HTML lug'ati · O'rtacha

Shu paytgacha o'rgangan to'rtta atamaning lug'atini `<dl>` bilan tuzing: teg, atribut, element, havola. Har bir izohda bitta misolni `<code>` ichida bering (teg belgilarini `&lt;` va `&gt;` bilan yozing).

```solution html
<h3>HTML lug'ati</h3>
<dl>
  <dt>Teg</dt>
  <dd>Burchakli qavs ichidagi buyruq, masalan <code>&lt;p&gt;</code>.</dd>
  <dt>Atribut</dt>
  <dd>Tegga qo'shimcha ma'lumot: <code>href="aloqa.html"</code>.</dd>
  <dt>Element</dt>
  <dd>Ochiluvchi teg, mazmun va yopiluvchi teg birgalikda: <code>&lt;h1&gt;Salom&lt;/h1&gt;</code>.</dd>
  <dt>Havola</dt>
  <dd>Boshqa sahifaga olib boruvchi element: <code>&lt;a&gt;</code>.</dd>
</dl>
```

### 5. Retseptlar sayti · Qiyin

Bitta retsept sahifasini barcha ro'yxat turlari bilan yozing:

* tepada `<nav>` ichida menyu-ro'yxat: «Bosh sahifa», «Retseptlar», «Aloqa» (nisbiy havolalar);
* `<h1>` — taom nomi, ostida `<dl>` bilan ma'lumot: tayyorlash vaqti, porsiyalar soni, qiyinligi;
* «Masalliqlar» — `<ul>`;
* «Tayyorlanishi» — `<ol>`, ikkinchi qadamning ichida ichki `<ul>` bilan kichik qadamlar;
* «Bezatish variantlari» — harflar bilan raqamlangan ro'yxat (a, b, c).

```solution html
<nav>
  <ul>
    <li><a href="index.html">Bosh sahifa</a></li>
    <li><a href="retseptlar.html">Retseptlar</a></li>
    <li><a href="aloqa.html">Aloqa</a></li>
  </ul>
</nav>

<h1>Mevali salat</h1>
<dl>
  <dt>Tayyorlash vaqti</dt>
  <dd>15 daqiqa</dd>
  <dt>Porsiyalar</dt>
  <dd>4 kishilik</dd>
  <dt>Qiyinligi</dt>
  <dd>Oson</dd>
</dl>

<h2>Masalliqlar</h2>
<ul>
  <li>Olma — 2 dona</li>
  <li>Banan — 2 dona</li>
  <li>Uzum — bir hovuch</li>
  <li>Qatiq — 1 stakan</li>
</ul>

<h2>Tayyorlanishi</h2>
<ol>
  <li>Mevalarni yaxshilab yuving.</li>
  <li>Mevalarni to'g'rang:
    <ul>
      <li>olmani kubik shaklida;</li>
      <li>bananni halqa shaklida;</li>
      <li>uzumni ikkiga bo'ling.</li>
    </ul>
  </li>
  <li>Hammasini idishga solib, ustiga qatiq quying va aralashtiring.</li>
</ol>

<h2>Bezatish variantlari</h2>
<ol type="a">
  <li>Yalpiz bargi bilan</li>
  <li>Maydalangan yong'oq bilan</li>
  <li>Asal bilan</li>
</ol>
```
