---
title: Formalar va forma elementlari
part: formalar
summary: form tegi; action, method (GET va POST), target, autocomplete, novalidate; label va for; input, select, option, optgroup, textarea, button, fieldset, legend, datalist, output
minutes: 35
w3s: html_forms html_forms_attributes html_form_elements
---

Forma foydalanuvchidan ma'lumot oladi: ism, parol, tanlov, xabar. Forma yuborilganda ma'lumot serverga boradi va u yerda qayta ishlanadi (saqlanadi, tekshiriladi). Bu darsda forma va uning elementlari o'rganiladi.

## Qoidalar

1. Forma `<form>` tegi bilan yoziladi. Hamma maydonlar uning ichida bo'ladi.
2. `action` — ma'lumot qaysi manzilga yuborilishi, `method` — qanday: `get` (ma'lumot manzilda ko'rinadi) yoki `post` (ko'rinmaydi).
3. Har bir maydonda `name` atributi bo'lishi **shart** — usiz maydon qiymati yuborilmaydi.
4. Har bir maydonning `<label>` i bo'lsin: `<label for="ism">` va `<input id="ism">` — `for` va `id` bir xil.
5. Parol va shaxsiy ma'lumotlar uchun doim `method="post"` ishlatiladi.
6. Bog'liq maydonlar `<fieldset>` bilan guruhlanadi, guruh nomi — `<legend>`.

## form tegi

```html
<form action="/qidiruv" method="get">
  <label for="soz">Qidiruv:</label>
  <input type="text" id="soz" name="soz">
  <input type="submit" value="Qidirish">
</form>
```

* `action="/qidiruv"` — ma'lumot `/qidiruv` manziliga yuboriladi;
* `method="get"` — natijada manzil `/qidiruv?soz=yozilgan+matn` ko'rinishida bo'ladi;
* `name="soz"` — yuborilgan ma'lumotda maydon nomi.

Natija oynasida forma serverga yuborilmaydi — bu yerda ma'lumot qabul qiladigan server yo'q. Uning o'rniga natija oynasida qaysi ma'lumot yuborilishi ko'rsatiladi: maydonga so'z yozib, «Qidirish» ni bosing.

## Forma atributlari

| Atribut | Nima qiladi |
|---|---|
| `action` | Ma'lumot yuboriladigan manzil. Yo'q bo'lsa — shu sahifaning o'zi |
| `method` | `get` yoki `post` (odatiy — `get`) |
| `target` | Natija qayerda ochiladi: `_self`, `_blank` |
| `autocomplete` | Brauzer avval kiritilgan qiymatlarni taklif qilsinmi: `on` / `off` |
| `novalidate` | Yuborishdan oldin tekshirmaslik |
| `enctype` | Fayl yuborilganda: `multipart/form-data` |
| `name` | Forma nomi |

### GET va POST

| | GET | POST |
|---|---|---|
| Ma'lumot qayerda | Manzil qatorida: `?ism=Aziza&yosh=13` | So'rov ichida, ko'rinmaydi |
| Hajm | Cheklangan (taxminan 2000 belgi) | Cheklanmagan |
| Sevimlilarga qo'shish | Mumkin | Mumkin emas |
| Qachon | Qidiruv, filtr | Ro'yxatdan o'tish, parol, fayl yuklash |

## label

`<label>` maydon nomini yozadi. U ikki narsa beradi:

* ekran o'qish dasturi maydon nima ekanini aytadi;
* label matnini bosganda maydon tanlanadi — kichik katakchalar uchun qulay.

```html
<form>
  <label for="ism">Ism:</label><br>
  <input type="text" id="ism" name="ism"><br>
  <label for="familiya">Familiya:</label><br>
  <input type="text" id="familiya" name="familiya"><br><br>
  <input type="checkbox" id="rozi" name="rozi">
  <label for="rozi">Qoidalarga roziman (shu matnni bosing)</label>
</form>
```

## Forma elementlari

### input

`<input>` — eng ko'p ishlatiladigan maydon. Uning ko'rinishi `type` ga bog'liq: matn, parol, raqam, sana va hokazo (22-dars).

### select va option — tanlash ro'yxati

```html
<form>
  <label for="shahar">Shahar:</label>
  <select id="shahar" name="shahar">
    <option value="toshkent">Toshkent</option>
    <option value="samarqand" selected>Samarqand</option>
    <option value="buxoro">Buxoro</option>
  </select>
  <br><br>
  <label for="fanlar">Fanlar (Ctrl bilan bir nechtasini tanlang):</label><br>
  <select id="fanlar" name="fanlar" size="4" multiple>
    <optgroup label="Aniq fanlar">
      <option value="mat">Matematika</option>
      <option value="fiz">Fizika</option>
    </optgroup>
    <optgroup label="Tillar">
      <option value="ona">Ona tili</option>
      <option value="ing">Ingliz tili</option>
    </optgroup>
  </select>
</form>
```

* `value` — serverga yuboriladigan qiymat, teglar orasidagi matn — ko'rinadigan qism;
* `selected` — boshidan tanlangan variant;
* `size="4"` — bir vaqtda 4 ta variant ko'rinadi;
* `multiple` — bir nechta variant tanlash mumkin;
* `<optgroup label="...">` — variantlarni guruhlaydi.

### textarea — ko'p qatorli matn

```html
<form>
  <label for="xabar">Xabaringiz:</label><br>
  <textarea id="xabar" name="xabar" rows="5" cols="40">Bu yerga yozing...</textarea>
</form>
```

`rows` — qatorlar soni, `cols` — kenglik (belgilar soni). O'lchamni CSS bilan ham berish mumkin: `style="width: 100%; height: 120px;"`.

### button

```html
<form>
  <button type="submit">Yuborish</button>
  <button type="reset">Tozalash</button>
  <button type="button">Oddiy tugma</button>
</form>
```

### fieldset va legend

```html
<form>
  <fieldset>
    <legend>Shaxsiy ma'lumotlar</legend>
    <label for="f-ism">Ism:</label>
    <input type="text" id="f-ism" name="ism"><br><br>
    <label for="f-yosh">Yosh:</label>
    <input type="number" id="f-yosh" name="yosh">
  </fieldset>
</form>
```

### datalist — taklif ro'yxati

`<datalist>` matn maydoniga variantlar taklif qiladi, lekin boshqa qiymat yozishga ham ruxsat beradi. `input` ning `list` atributi `datalist` ning `id` siga teng bo'ladi:

```html
<form>
  <label for="brauzer">Brauzeringiz:</label>
  <input list="brauzerlar" id="brauzer" name="brauzer">
  <datalist id="brauzerlar">
    <option value="Chrome"></option>
    <option value="Firefox"></option>
    <option value="Edge"></option>
    <option value="Safari"></option>
  </datalist>
</form>
<p>Maydonni bosing yoki birinchi harfni yozing.</p>
```

### output — hisob natijasi

`<output>` hisob-kitob natijasini ko'rsatish uchun. Odatda JavaScript bilan ishlaydi (bu yerda ishlamaydi, kodni ko'ring):

```htm
<form oninput="natija.value = parseInt(a.value) + parseInt(b.value)">
  <input type="number" id="a" value="5"> +
  <input type="number" id="b" value="3"> =
  <output name="natija" for="a b">8</output>
</form>
```

## Nima qilish kerak

1. Saytingizda «Aloqa» sahifasini yarating va unga `method="post"` li forma qo'ying.
2. Formaga ism, email maydonlari va xabar uchun `<textarea>` qo'shing. Har birining `name` va `<label>` i bo'lsin.
3. «Mavzu» uchun `<select>` qo'shing: 3–4 ta variant.
4. Maydonlarni `<fieldset>` va `<legend>` bilan guruhlang.
5. Label matnini bosib, maydon tanlanishini tekshiring.

## O'zingizni tekshiring

```quiz
? Forma ma'lumoti qaysi manzilga yuborilishini qaysi atribut belgilaydi?
- `method`
+ `action`
- `target`
- `name`

? Parol yuboriladigan formada qaysi method ishlatiladi?
- `get`
+ `post`
- `put`
- Farqi yo'q

? `name` atributi bo'lmagan maydon qiymati yuboriladimi?
- Ha, `id` bilan yuboriladi
+ Yo'q, yuborilmaydi
- Ha, `label` bilan yuboriladi
- Faqat GET da yuboriladi

? `<label for="email">` qaysi maydonga bog'lanadi?
- `name="email"` bo'lgan maydonga
+ `id="email"` bo'lgan maydonga
- Keyingi har qanday maydonga
- `type="email"` bo'lgan maydonga

? Ochiladigan tanlash ro'yxati qaysi teg?
- `<list>`
- `<option>`
+ `<select>`
- `<datalist>`

? Maydonlar guruhining nomi qaysi teg bilan yoziladi?
- `<label>`
- `<caption>`
+ `<legend>`
- `<title>`
```

## Topshiriqlar

### 1. Kirish formasi · Oson

Kirish formasi yozing: «Login» (`text`) va «Parol» (`password`) maydonlari, har biri `label` bilan, va «Kirish» tugmasi. Forma `/kirish` ga `post` bilan yuborilsin.

```solution html
<form action="/kirish" method="post">
  <label for="login">Login:</label><br>
  <input type="text" id="login" name="login"><br>
  <label for="parol">Parol:</label><br>
  <input type="password" id="parol" name="parol"><br><br>
  <button type="submit">Kirish</button>
</form>
```

### 2. Sinf tanlash · Oson

`<select>` yozing: 5 dan 11 gacha sinflar, 7-sinf boshidan tanlangan. `label` bilan.

```solution html
<form>
  <label for="sinf">Sinfingiz:</label>
  <select id="sinf" name="sinf">
    <option value="5">5-sinf</option>
    <option value="6">6-sinf</option>
    <option value="7" selected>7-sinf</option>
    <option value="8">8-sinf</option>
    <option value="9">9-sinf</option>
    <option value="10">10-sinf</option>
    <option value="11">11-sinf</option>
  </select>
</form>
```

### 3. Aloqa formasi · O'rtacha

Aloqa formasi yozing (`post`, `/aloqa`):

* ism va email maydonlari;
* «Mavzu» — `<select>`, ikkita `<optgroup>`: «Darslar» (2 ta variant) va «Boshqa» (2 ta variant);
* xabar — `<textarea>`, 4 qator;
* «Yuborish» va «Tozalash» tugmalari.

```solution html
<form action="/aloqa" method="post">
  <label for="a-ism">Ism:</label><br>
  <input type="text" id="a-ism" name="ism"><br>
  <label for="a-email">Email:</label><br>
  <input type="email" id="a-email" name="email"><br>
  <label for="a-mavzu">Mavzu:</label><br>
  <select id="a-mavzu" name="mavzu">
    <optgroup label="Darslar">
      <option value="jadval">Dars jadvali</option>
      <option value="baho">Baholar</option>
    </optgroup>
    <optgroup label="Boshqa">
      <option value="taklif">Taklif</option>
      <option value="shikoyat">Shikoyat</option>
    </optgroup>
  </select><br>
  <label for="a-xabar">Xabar:</label><br>
  <textarea id="a-xabar" name="xabar" rows="4"></textarea><br>
  <button type="submit">Yuborish</button>
  <button type="reset">Tozalash</button>
</form>
```

### 4. Taklifli maydon · O'rtacha

«Sevimli faningiz» maydoni yozing: `<datalist>` bilan kamida 5 ta fan taklif qilsin. Maydonning ostida `<fieldset>` ichida yana bir maydon: «Nima uchun?» — `<textarea>`. `<legend>` — «So'rovnoma».

```solution html
<form>
  <fieldset>
    <legend>So'rovnoma</legend>
    <label for="fan">Sevimli faningiz:</label>
    <input list="fanlar-royxati" id="fan" name="fan">
    <datalist id="fanlar-royxati">
      <option value="Matematika"></option>
      <option value="Fizika"></option>
      <option value="Informatika"></option>
      <option value="Tarix"></option>
      <option value="Biologiya"></option>
    </datalist>
    <br><br>
    <label for="sabab">Nima uchun?</label><br>
    <textarea id="sabab" name="sabab" rows="3"></textarea>
  </fieldset>
</form>
```

### 5. Ro'yxatdan o'tish · Qiyin

To'garakka ro'yxatdan o'tish formasini yozing:

* `action="/togarak"`, `method="post"`, `autocomplete="off"`;
* 1-guruh (`fieldset` «O'quvchi»): ism, familiya, sinf (`select`);
* 2-guruh (`fieldset` «To'garak»): to'garaklar ro'yxati — `select` `multiple` bilan, `size="4"`, kamida 4 ta variant;
* izoh uchun `textarea`;
* hamma maydonlarda `id`, `name` va `label`;
* «Ro'yxatdan o'tish» tugmasi.

```solution html
<form action="/togarak" method="post" autocomplete="off">
  <fieldset>
    <legend>O'quvchi</legend>
    <label for="r-ism">Ism:</label>
    <input type="text" id="r-ism" name="ism"><br><br>
    <label for="r-fam">Familiya:</label>
    <input type="text" id="r-fam" name="familiya"><br><br>
    <label for="r-sinf">Sinf:</label>
    <select id="r-sinf" name="sinf">
      <option value="5">5</option>
      <option value="6">6</option>
      <option value="7">7</option>
    </select>
  </fieldset>
  <fieldset>
    <legend>To'garak</legend>
    <label for="r-tog">To'garaklar (bir nechtasini tanlash mumkin):</label><br>
    <select id="r-tog" name="togaraklar" multiple size="4">
      <option value="dastur">Dasturlash</option>
      <option value="shaxmat">Shaxmat</option>
      <option value="futbol">Futbol</option>
      <option value="rasm">Rasm chizish</option>
    </select><br><br>
    <label for="r-izoh">Izoh:</label><br>
    <textarea id="r-izoh" name="izoh" rows="3"></textarea>
  </fieldset>
  <button type="submit">Ro'yxatdan o'tish</button>
</form>
```
