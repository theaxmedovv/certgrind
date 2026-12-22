---
title: Formalar
part: html-tuzilma
summary: form, input turlari, label, radio va checkbox, textarea, select, tekshiruvlar (required, min, pattern), fieldset, get va post
minutes: 30
---

Ro'yxatdan o'tish, saytga kirish, qidiruv, so'rovnoma, buyurtma — foydalanuvchidan ma'lumot olishning hammasi **forma** orqali bo'ladi. HTML formaning ko'rinishini va maydonlarini yaratadi, hatto kiritilgan ma'lumotni tekshiradi ham: email to'g'ri yozilganmi, majburiy maydon to'ldirilganmi.

## Qoidalar

1. Forma `<form>` ichida yoziladi: `action` — ma'lumot qayerga yuboriladi, `method` — qanday usulda (`get` yoki `post`).
2. Har bir maydonda `name` bo'lsin — `name` siz maydonning qiymati umuman yuborilmaydi.
3. Har bir maydonning yozuvi `<label>` bilan yoziladi: `<label for="ism">` va `<input id="ism">` — `for` va `id` bir xil bo'ladi.
4. Maydonga mos `type` tanlang: `email`, `number`, `password`, `date`, `tel`… Telefonda mos klaviatura chiqadi, brauzer qiymatni o'zi tekshiradi.
5. Majburiy maydonga `required` yoziladi; cheklovlar: `min`, `max`, `minlength`, `maxlength`, `pattern`.
6. Bir nechta variantdan **bittasi** tanlansa — `radio` (hammasining `name` i bir xil), **bir nechtasi** — `checkbox`.
7. Uzun matn uchun `<textarea>`, ro'yxatdan tanlash uchun `<select>` va `<option>` ishlatiladi.
8. Yuborish tugmasi — `<button type="submit">`. Parol va shaxsiy ma'lumotlar faqat `method="post"` bilan yuboriladi.

## Birinchi forma

```html
<form action="/salom" method="get">
  <label for="ism">Ismingiz:</label>
  <input type="text" id="ism" name="ism" placeholder="Masalan, Aziza">
  <button type="submit">Yuborish</button>
</form>
```

| Kod | Vazifasi |
|---|---|
| `<form action="/salom" method="get">` | Forma; ma'lumot `/salom` manziliga `get` usulida yuboriladi |
| `<label for="ism">` | Maydon yozuvi. `for="ism"` — u `id="ism"` maydonga tegishli |
| `<input type="text">` | Bir qatorli matn maydoni (`<input>` — bo'sh element) |
| `name="ism"` | Yuborilganda qiymat shu nom bilan ketadi: `ism=Aziza` |
| `placeholder` | Maydon bo'sh turganda ko'rinadigan xira maslahat matn |
| `<button type="submit">` | Formani yuboradigan tugma |

Ismingizni yozib, **Yuborish** ni bosing: natija oynasi formani haqiqatan yubormaydi, lekin pastda serverga qanday ma'lumot ketishini ko'rsatadi.

!!! tip "label'ni bosib ko'ring"
    «Ismingiz:» yozuvini bosing — kursor maydonga o'tadi. `label` bilan bog'langan maydonni bosish oson (ayniqsa telefonda), ekran o'quvchi dasturlar esa maydon nima uchunligini aytadi.

## input turlari

`type` atributi maydonning turini belgilaydi. Bitta teg — o'nlab har xil maydon:

```html
<form>
  <p><label for="e">Email:</label> <input type="email" id="e" name="email"></p>
  <p><label for="p">Parol:</label> <input type="password" id="p" name="parol"></p>
  <p><label for="y">Yosh:</label> <input type="number" id="y" name="yosh" min="7" max="18"></p>
  <p><label for="t">Telefon:</label> <input type="tel" id="t" name="tel"></p>
  <p><label for="s">Tug'ilgan kun:</label> <input type="date" id="s" name="sana"></p>
  <p><label for="r">Sevimli rang:</label> <input type="color" id="r" name="rang" value="#6c3bff"></p>
  <p><label for="o">Ovoz balandligi:</label> <input type="range" id="o" name="ovoz" min="0" max="10"></p>
  <p><label for="f">Rasm:</label> <input type="file" id="f" name="rasm"></p>
  <button type="submit">Yuborish</button>
</form>
```

| type | Nima uchun | Xususiyati |
|---|---|---|
| `text` | Oddiy matn | Standart tur |
| `email` | Pochta manzili | `@` borligini tekshiradi |
| `password` | Parol | Belgilar nuqta bo'lib ko'rinadi |
| `number` | Son | Tugmachalar bilan oshiriladi, `min`/`max` |
| `tel` | Telefon | Telefonda raqamli klaviatura |
| `date` | Sana | Kalendar ochiladi |
| `color` | Rang | Rang tanlagich |
| `range` | Taxminiy son | Surgich (slider) |
| `file` | Fayl yuklash | Fayl tanlash oynasi |

## radio va checkbox

**radio** — faqat bittasini tanlash mumkin bo'lgan variantlar. Ular bitta guruh bo'lishi uchun hammasining `name` i bir xil bo'ladi. **checkbox** — istalgancha belgilash mumkin:

```html
<form>
  <p>Sevimli faslingiz:</p>
  <input type="radio" id="bahor" name="fasl" value="bahor">
  <label for="bahor">Bahor</label>
  <input type="radio" id="yoz" name="fasl" value="yoz" checked>
  <label for="yoz">Yoz</label>
  <input type="radio" id="qish" name="fasl" value="qish">
  <label for="qish">Qish</label>

  <p>Qaysi to'garaklarga qatnashasiz?</p>
  <input type="checkbox" id="shaxmat" name="togarak" value="shaxmat">
  <label for="shaxmat">Shaxmat</label>
  <input type="checkbox" id="futbol" name="togarak" value="futbol">
  <label for="futbol">Futbol</label>
  <input type="checkbox" id="rasm" name="togarak" value="rasm">
  <label for="rasm">Rasm</label>

  <p><button type="submit">Yuborish</button></p>
</form>
```

* `value` — tanlanganda yuboriladigan qiymat (`fasl=yoz`);
* `checked` — sahifa ochilganda oldindan belgilangan.

Bir nechta to'garakni belgilab yuboring: `togarak` nomi bir necha marta ketadi.

## textarea va select

```html
<form>
  <p>
    <label for="shahar">Shahringiz:</label>
    <select id="shahar" name="shahar">
      <option value="">— tanlang —</option>
      <option value="toshkent">Toshkent</option>
      <option value="samarqand">Samarqand</option>
      <option value="buxoro">Buxoro</option>
    </select>
  </p>
  <p>
    <label for="fikr">Fikringiz:</label><br>
    <textarea id="fikr" name="fikr" rows="4" cols="35" placeholder="Bu yerga yozing..."></textarea>
  </p>
  <button type="submit">Yuborish</button>
</form>
```

* `<select>` — ochiluvchi ro'yxat, har bir variant — `<option>`; `value` yuboriladi, teglar orasidagi matn ko'rinadi;
* `<textarea>` — ko'p qatorli matn; `rows` — qatorlar, `cols` — kenglik (belgilarda). U `<input>` dan farqli ravishda yopiluvchi tegga ega.

## Tekshiruvlar

Brauzer forma yuborilishidan oldin ma'lumotni o'zi tekshira oladi. Quyidagi formani bo'sh holda yoki qisqa ism bilan yuborishga harakat qiling:

```html
<form>
  <p>
    <label for="ism2">Ism (kamida 2 harf):</label>
    <input type="text" id="ism2" name="ism" required minlength="2">
  </p>
  <p>
    <label for="email2">Email:</label>
    <input type="email" id="email2" name="email" required>
  </p>
  <p>
    <label for="sinf">Sinf (1–11):</label>
    <input type="number" id="sinf" name="sinf" min="1" max="11" required>
  </p>
  <p>
    <label for="kod">Promo-kod (4 ta raqam):</label>
    <input type="text" id="kod" name="kod" pattern="[0-9]{4}" title="Aynan 4 ta raqam">
  </p>
  <button type="submit">Ro'yxatdan o'tish</button>
</form>
```

| Atribut | Tekshiradi |
|---|---|
| `required` | Maydon bo'sh emasligini |
| `minlength` / `maxlength` | Matn uzunligini |
| `min` / `max` | Son yoki sananing chegarasini |
| `pattern` | Qiymat namunaga mosligini (`[0-9]{4}` — aynan 4 ta raqam) |
| `type="email"` | Pochta manzili ko'rinishini |

!!! warning "Brauzer tekshiruvi — yordamchi, xolos"
    Brauzerdagi tekshiruvni chetlab o'tish mumkin, shuning uchun server ma'lumotni baribir qaytadan tekshiradi. Brauzer tekshiruvi foydalanuvchiga xatoni darhol ko'rsatish uchun kerak.

## fieldset va legend

Katta formani mantiqiy qismlarga bo'lish uchun `<fieldset>` ishlatiladi, `<legend>` esa qismning nomi:

```html
<form>
  <fieldset>
    <legend>Shaxsiy ma'lumotlar</legend>
    <label for="ism3">Ism:</label>
    <input type="text" id="ism3" name="ism">
  </fieldset>
  <fieldset>
    <legend>Aloqa</legend>
    <label for="tel3">Telefon:</label>
    <input type="tel" id="tel3" name="tel">
  </fieldset>
  <p><button type="submit">Yuborish</button></p>
</form>
```

## get va post

| | `method="get"` | `method="post"` |
|---|---|---|
| Ma'lumot qayerda | Manzil satrida: `qidiruv?soz=olma` | So'rovning ichida, ko'rinmaydi |
| Qachon | Qidiruv, saralash — natijani ulashish mumkin | Ro'yxatdan o'tish, parol, buyurtma |
| Hajmi | Cheklangan | Katta (fayllar ham) |

Google'da qidirganingizda manzil satrida `?q=...` paydo bo'ladi — bu `get` usuli.

## Nima qilish kerak

1. `forma.html` faylini yarating. Maktab to'garagiga yozilish formasini rejalashtiring: qanday ma'lumot kerak?
2. `<form action="/yozilish" method="post">` yozing.
3. Ism, familiya va yosh maydonlarini qo'shing — har biriga `label`, `id`, `name` va mos `type`.
4. Majburiy maydonlarga `required`, yoshga `min` va `max` qo'shing.
5. To'garakni `radio` bilan, qo'shimcha qiziqishlarni `checkbox` bilan tanlatib qo'ying.
6. «Yuborish» tugmasini qo'shing va formani bo'sh holda yuborib ko'ring — brauzer nima deydi?
7. Hammasini to'g'ri to'ldirib yuboring: brauzer `/yozilish` sahifasini topa olmaydi (bizda server yo'q), lekin `F12` → **Network** bo'limida qanday ma'lumot ketganini ko'rasiz.

## O'zingizni tekshiring

```quiz
? Qaysi atribut bo'lmasa, maydon qiymati umuman yuborilmaydi?
- `id`
+ `name`
- `placeholder`
- `type`
> Yuborilganda ma'lumot `name=qiymat` ko'rinishida ketadi.

? `<label for="email">` qaysi maydonga bog'lanadi?
- `name="email"` bo'lgan maydonga
+ `id="email"` bo'lgan maydonga
- Undan keyingi birinchi maydonga
- `type="email"` bo'lgan maydonga

? Uchta variantdan faqat **bittasini** tanlash uchun nima kerak?
- Uchta `checkbox`, `name` lari har xil
+ Uchta `radio`, `name` lari bir xil
- Uchta `radio`, `name` lari har xil
- Uchta `text` maydon
> Bir xil `name` radio tugmalarni bitta guruhga birlashtiradi.

? Maydon bo'sh qolmasligi uchun qaysi atribut yoziladi?
- `needed`
- `minlength="0"`
+ `required`
- `value`

? Parolni yuboradigan forma uchun qaysi usul to'g'ri?
- `method="get"`
+ `method="post"`
- `method="send"`
- Usul muhim emas
> `get` da ma'lumot manzil satrida ko'rinib qoladi.

? Ko'p qatorli matn maydoni qaysi?
- `<input type="text">`
- `<input type="lines">`
+ `<textarea>`
- `<select>`
```

## Topshiriqlar

### 1. Kirish formasi · Oson

Saytga kirish formasini yozing: «Login» (matn) va «Parol» maydonlari (ikkalasi majburiy), har birida `label`, va «Kirish» tugmasi. Forma `post` usulida `/kirish` manziliga yuborilsin.

```solution html
<form action="/kirish" method="post">
  <p>
    <label for="login">Login:</label>
    <input type="text" id="login" name="login" required>
  </p>
  <p>
    <label for="parol">Parol:</label>
    <input type="password" id="parol" name="parol" required>
  </p>
  <button type="submit">Kirish</button>
</form>
```

### 2. Forma ishlamayapti · Oson

Bu formada ikkita xato bor: yozuvni bosganda kursor maydonga o'tmaydi va yuborilganda email umuman ketmaydi. Tuzating.

```html
<!-- Bu kodda xato bor: label va maydon bog'lanmagan -->
<form>
  <label for="pochta">Email:</label>
  <input type="email" id="email">
  <button type="submit">Obuna bo'lish</button>
</form>
```

```solution html
<form>
  <label for="pochta">Email:</label>
  <input type="email" id="pochta" name="email">
  <button type="submit">Obuna bo'lish</button>
</form>
```

### 3. So'rovnoma · O'rtacha

«Sevimli fan» so'rovnomasi: bitta fanni tanlash uchun uchta `radio` (biri oldindan tanlangan) va bo'sh vaqtda nima qilishni bir nechta belgilash uchun uchta `checkbox`. Har bir variantning o'z `label` i, `value` si bo'lsin.

```solution html
<form>
  <p>Eng sevimli faningiz:</p>
  <input type="radio" id="mat" name="fan" value="matematika" checked>
  <label for="mat">Matematika</label>
  <input type="radio" id="inf" name="fan" value="informatika">
  <label for="inf">Informatika</label>
  <input type="radio" id="bio" name="fan" value="biologiya">
  <label for="bio">Biologiya</label>

  <p>Bo'sh vaqtingizda nima qilasiz?</p>
  <input type="checkbox" id="kitob" name="hobbi" value="kitob">
  <label for="kitob">Kitob o'qiyman</label>
  <input type="checkbox" id="sport" name="hobbi" value="sport">
  <label for="sport">Sport bilan shug'ullanaman</label>
  <input type="checkbox" id="kod" name="hobbi" value="dasturlash">
  <label for="kod">Dasturlayman</label>

  <p><button type="submit">Javob berish</button></p>
</form>
```

### 4. Kitob buyurtmasi · O'rtacha

Kutubxonadan kitob buyurtma qilish formasi, ikkita `fieldset` bilan:

* «Kitob»: kitobni `<select>` dan tanlash (kamida 3 ta), nusxalar soni (1 dan 3 gacha, son maydoni);
* «Olib ketish»: sana maydoni va izoh uchun `<textarea>`;
* barcha maydonlar majburiy (izohdan tashqari), «Buyurtma berish» tugmasi.

```solution html
<form action="/buyurtma" method="post">
  <fieldset>
    <legend>Kitob</legend>
    <p>
      <label for="kitob">Kitob:</label>
      <select id="kitob" name="kitob" required>
        <option value="">— tanlang —</option>
        <option value="otkan-kunlar">O'tkan kunlar</option>
        <option value="shum-bola">Shum bola</option>
        <option value="sariq-dev">Sariq devni minib</option>
      </select>
    </p>
    <p>
      <label for="soni">Nusxalar soni:</label>
      <input type="number" id="soni" name="soni" min="1" max="3" value="1" required>
    </p>
  </fieldset>
  <fieldset>
    <legend>Olib ketish</legend>
    <p>
      <label for="sana">Sana:</label>
      <input type="date" id="sana" name="sana" required>
    </p>
    <p>
      <label for="izoh">Izoh:</label><br>
      <textarea id="izoh" name="izoh" rows="3" cols="35"></textarea>
    </p>
  </fieldset>
  <p><button type="submit">Buyurtma berish</button></p>
</form>
```

### 5. Olimpiadaga ro'yxatdan o'tish · Qiyin

Fan olimpiadasiga ro'yxatdan o'tish formasini yozing (`post`, `/olimpiada`). Talablar:

* «Shaxsiy ma'lumotlar» qismi: ism va familiya (majburiy, kamida 2 harf), tug'ilgan sana, sinf (`<select>`: 5–11);
* «Aloqa» qismi: email (majburiy) va telefon — `+998` va 9 ta raqam ko'rinishida bo'lishi `pattern` bilan tekshirilsin, maslahat (`placeholder`) va `title` izohi bilan;
* «Fan» qismi: matematika, informatika, fizika — faqat bittasi, majburiy;
* «Qo'shimcha»: olimpiadadagi tajriba haqida `textarea` (200 belgidan oshmasin) va «Qoidalar bilan tanishdim» `checkbox` i — belgilanishi majburiy;
* har bir maydonning `label` i bor va `for`/`id` lar to'g'ri bog'langan.

```solution html
<form action="/olimpiada" method="post">
  <fieldset>
    <legend>Shaxsiy ma'lumotlar</legend>
    <p>
      <label for="ism">Ism:</label>
      <input type="text" id="ism" name="ism" required minlength="2">
    </p>
    <p>
      <label for="familiya">Familiya:</label>
      <input type="text" id="familiya" name="familiya" required minlength="2">
    </p>
    <p>
      <label for="tugilgan">Tug'ilgan sana:</label>
      <input type="date" id="tugilgan" name="tugilgan_sana">
    </p>
    <p>
      <label for="sinf">Sinf:</label>
      <select id="sinf" name="sinf" required>
        <option value="">—</option>
        <option>5</option>
        <option>6</option>
        <option>7</option>
        <option>8</option>
        <option>9</option>
        <option>10</option>
        <option>11</option>
      </select>
    </p>
  </fieldset>

  <fieldset>
    <legend>Aloqa</legend>
    <p>
      <label for="email">Email:</label>
      <input type="email" id="email" name="email" required>
    </p>
    <p>
      <label for="tel">Telefon:</label>
      <input type="tel" id="tel" name="tel" placeholder="+998901234567"
             pattern="\+998[0-9]{9}" title="+998 va 9 ta raqam, masalan +998901234567">
    </p>
  </fieldset>

  <fieldset>
    <legend>Fan</legend>
    <input type="radio" id="f-mat" name="fan" value="matematika" required>
    <label for="f-mat">Matematika</label>
    <input type="radio" id="f-inf" name="fan" value="informatika">
    <label for="f-inf">Informatika</label>
    <input type="radio" id="f-fiz" name="fan" value="fizika">
    <label for="f-fiz">Fizika</label>
  </fieldset>

  <fieldset>
    <legend>Qo'shimcha</legend>
    <p>
      <label for="tajriba">Olimpiadalardagi tajribangiz:</label><br>
      <textarea id="tajriba" name="tajriba" rows="3" cols="40" maxlength="200"></textarea>
    </p>
    <p>
      <input type="checkbox" id="qoidalar" name="qoidalar" value="ha" required>
      <label for="qoidalar">Qoidalar bilan tanishdim</label>
    </p>
  </fieldset>

  <p><button type="submit">Ro'yxatdan o'tish</button></p>
</form>
```
