---
title: input turlari va atributlari
part: formalar
summary: input turlari — text, password, email, number, tel, url, search, date, time, color, range, checkbox, radio, file, hidden, submit, reset; atributlar — value, placeholder, readonly, disabled, size, maxlength, min, max, step, multiple, autofocus; form, formaction, formmethod, formtarget, formnovalidate
minutes: 35
w3s: html_form_input_types html_form_attributes html_form_attributes_form
---

`<input>` ning `type` atributi maydon turini belgilaydi: matn, parol, raqam, sana, rang va boshqalar. Har bir tur o'z klaviaturasini (telefonda), tekshiruvini va ko'rinishini beradi. Atributlar esa maydonning boshlang'ich qiymati, chegaralari va holatini belgilaydi.

## Qoidalar

1. `<input>` bo'sh element: yopiluvchi tegi yo'q. Turi `type` atributida: `<input type="email">`.
2. `type` yozilmasa, maydon oddiy matn (`text`) bo'ladi.
3. Mos turni tanlang: email — `email`, telefon — `tel`, son — `number`, sana — `date`. Telefon shunda mos klaviaturani ochadi.
4. Radio tugmalarda bir guruhdagi hamma variantning `name` i bir xil bo'ladi — shunda faqat bittasini tanlash mumkin.
5. `readonly` maydon o'zgarmaydi, lekin yuboriladi; `disabled` maydon o'zgarmaydi va **yuborilmaydi**.
6. `form*` atributlari (`formaction`, `formmethod`, ...) tugmada yoziladi va shu tugma uchun formaning atributlarini almashtiradi.

## Matn maydonlari

```html
<form>
  <label for="t1">Matn (text):</label><br>
  <input type="text" id="t1" name="ism" placeholder="Ismingiz"><br>
  <label for="t2">Parol (password):</label><br>
  <input type="password" id="t2" name="parol"><br>
  <label for="t3">Email:</label><br>
  <input type="email" id="t3" name="email" placeholder="ism@example.uz"><br>
  <label for="t4">Telefon (tel):</label><br>
  <input type="tel" id="t4" name="tel" placeholder="+998 90 123 45 67"><br>
  <label for="t5">Sayt (url):</label><br>
  <input type="url" id="t5" name="sayt" placeholder="https://"><br>
  <label for="t6">Qidiruv (search):</label><br>
  <input type="search" id="t6" name="q">
</form>
```

* `password` — yozilgan belgilar nuqta bo'lib ko'rinadi;
* `email` va `url` — yuborishda to'g'ri yozilganini tekshiradi;
* `tel` — telefonda raqamli klaviatura ochadi;
* `placeholder` — maydon bo'sh bo'lganda ko'rinadigan namuna matn. U `label` o'rnini bosmaydi.

## Son, sana va rang

```html
<form>
  <label for="n1">Yosh (number, 7–18):</label>
  <input type="number" id="n1" name="yosh" min="7" max="18" value="13"><br><br>
  <label for="n2">Ovoz balandligi (range):</label>
  <input type="range" id="n2" name="ovoz" min="0" max="100" step="10" value="50"><br><br>
  <label for="n3">Tug'ilgan kun (date):</label>
  <input type="date" id="n3" name="sana" min="2008-01-01" max="2020-12-31"><br><br>
  <label for="n4">Vaqt (time):</label>
  <input type="time" id="n4" name="vaqt"><br><br>
  <label for="n5">Sana va vaqt (datetime-local):</label>
  <input type="datetime-local" id="n5" name="uchrashuv"><br><br>
  <label for="n6">Oy (month):</label>
  <input type="month" id="n6" name="oy">
  <label for="n7">Hafta (week):</label>
  <input type="week" id="n7" name="hafta"><br><br>
  <label for="n8">Sevimli rang (color):</label>
  <input type="color" id="n8" name="rang" value="#2563eb">
</form>
```

* `min`, `max` — eng kichik va eng katta qiymat;
* `step` — qadam: `step="10"` bo'lsa, faqat 0, 10, 20, ... qiymatlar;
* `range` — surgich: aniq son emas, taxminiy qiymat uchun;
* `date`, `time`, `color` — brauzer o'z tanlash oynasini ochadi.

## Tanlov: checkbox va radio

```html
<form>
  <p>Jinsingiz (radio — bittasini tanlang):</p>
  <input type="radio" id="r1" name="jins" value="o'g'il">
  <label for="r1">O'g'il bola</label><br>
  <input type="radio" id="r2" name="jins" value="qiz">
  <label for="r2">Qiz bola</label>
  <p>Qiziqishlaringiz (checkbox — bir nechtasini tanlash mumkin):</p>
  <input type="checkbox" id="c1" name="qiziqish" value="sport" checked>
  <label for="c1">Sport</label><br>
  <input type="checkbox" id="c2" name="qiziqish" value="kitob">
  <label for="c2">Kitob</label><br>
  <input type="checkbox" id="c3" name="qiziqish" value="dastur">
  <label for="c3">Dasturlash</label>
</form>
```

* radio: ikkala variantda `name="jins"` — shuning uchun faqat bittasi tanlanadi;
* `value` — tanlanganda yuboriladigan qiymat;
* `checked` — boshidan tanlangan.

## Fayl, yashirin maydon va tugmalar

```html
<form>
  <label for="f1">Rasm yuklash:</label>
  <input type="file" id="f1" name="rasm" accept="image/*" multiple><br><br>
  <input type="hidden" name="sinf_id" value="7">
  <input type="submit" value="Yuborish">
  <input type="reset" value="Tozalash">
  <input type="button" value="Oddiy tugma">
  <input type="image" src="/static/img/frontend/olma.svg" alt="Rasmli yuborish tugmasi" width="40" height="40">
</form>
```

* `file` — fayl tanlash; `accept="image/*"` — faqat rasmlar; `multiple` — bir nechta fayl;
* `hidden` — ko'rinmaydigan maydon, lekin qiymati yuboriladi;
* `submit` va `reset` — `<button>` bilan bir xil vazifa; `value` — tugma matni;
* `image` — rasmli yuborish tugmasi.

Fayl yuboriladigan formada `method="post"` va `enctype="multipart/form-data"` bo'lishi kerak.

## input atributlari

| Atribut | Nima qiladi |
|---|---|
| `value` | Boshlang'ich qiymat |
| `placeholder` | Bo'sh maydondagi namuna matn |
| `readonly` | Faqat o'qish uchun, qiymat yuboriladi |
| `disabled` | O'chirilgan, qiymat yuborilmaydi |
| `size` | Maydon kengligi (belgilar soni) |
| `maxlength` | Eng ko'p belgilar soni |
| `min`, `max`, `step` | Son va sana chegaralari, qadam |
| `multiple` | Bir nechta qiymat (email, file) |
| `required` | Majburiy maydon (23-dars) |
| `pattern` | Qiymat namunasi (23-dars) |
| `autofocus` | Sahifa ochilganda shu maydon tanlangan bo'ladi |
| `autocomplete` | Brauzer taklifi: `on` / `off` |
| `list` | `<datalist>` bilan bog'lash |
| `width`, `height` | Faqat `type="image"` uchun |

```html
<form>
  <label for="a1">Maktab (readonly):</label>
  <input type="text" id="a1" name="maktab" value="45-maktab" readonly><br><br>
  <label for="a2">Hisob raqami (disabled):</label>
  <input type="text" id="a2" name="raqam" value="000123" disabled><br><br>
  <label for="a3">Laqab (ko'pi bilan 10 belgi):</label>
  <input type="text" id="a3" name="laqab" maxlength="10" size="12"><br><br>
  <label for="a4">Bir nechta email (vergul bilan):</label>
  <input type="email" id="a4" name="emaillar" multiple>
  <br><br>
  <input type="submit" value="Yuborish">
</form>
<p>«Yuborish» ni bosing: «raqam» maydoni yuborilgan ma'lumotda yo'q — u disabled.</p>
```

## Tugmadagi form* atributlari

Ba'zan bitta formada ikki xil tugma kerak: «Saqlash» bir manzilga, «Qoralama» boshqasiga. Buning uchun tugmada `form*` atributlari yoziladi:

| Atribut | Formaning qaysi atributini almashtiradi |
|---|---|
| `formaction` | `action` |
| `formmethod` | `method` |
| `formenctype` | `enctype` |
| `formtarget` | `target` |
| `formnovalidate` | `novalidate` (tekshirmasdan yuborish) |

```html
<form action="/saqlash" method="post">
  <label for="m1">Maqola sarlavhasi:</label>
  <input type="text" id="m1" name="sarlavha" required>
  <br><br>
  <button type="submit">Chop etish</button>
  <button type="submit" formaction="/qoralama" formnovalidate>Qoralama saqlash</button>
  <button type="submit" formmethod="get" formtarget="_blank">Oldindan ko'rish</button>
</form>
<p>Maydonni bo'sh qoldirib uchala tugmani sinang: «Qoralama» tekshiruvsiz yuboriladi.</p>
```

### form atributi

`form` atributi bilan maydon `<form>` tegidan tashqarida tursa ham, shu formaga tegishli bo'ladi. Qiymati — formaning `id` si:

```html
<form id="royxat" action="/royxat">
  <label for="b1">Ism:</label>
  <input type="text" id="b1" name="ism">
  <button type="submit">Yuborish</button>
</form>
<p>Bu maydon forma tashqarisida, lekin u bilan birga yuboriladi:</p>
<label for="b2">Familiya:</label>
<input type="text" id="b2" name="familiya" form="royxat">
```

## Nima qilish kerak

1. Aloqa formangizdagi maydonlarga to'g'ri `type` bering: `email`, `tel`.
2. «Yosh» maydonini `number` qilib, `min` va `max` bering.
3. Formaga radio guruh (masalan, «Qanday bog'lanaylik: telefon yoki email») va checkbox guruh qo'shing.
4. Har bir matn maydoniga `placeholder` va `maxlength` qo'shing.
5. Formani natija oynasida yuborib, qaysi maydonlar va qiymatlar yuborilishini tekshiring.

## O'zingizni tekshiring

```quiz
? `type` yozilmagan `<input>` qanday maydon bo'ladi?
+ `text`
- `password`
- `hidden`
- Hech qanday — xato

? Radio tugmalardan faqat bittasini tanlash uchun nima kerak?
- Har birida har xil `name`
+ Guruhdagi hammasida bir xil `name`
- `multiple` atributi
- `checked` atributi

? `readonly` va `disabled` farqi nima?
- Farqi yo'q
+ `readonly` qiymati yuboriladi, `disabled` niki yuborilmaydi
- `disabled` qiymati yuboriladi, `readonly` niki yo'q
- `readonly` faqat raqamlar uchun

? Faqat 0, 5, 10, 15 ... qiymatlar uchun qaysi atribut?
- `min="5"`
+ `step="5"`
- `max="5"`
- `size="5"`

? Rang tanlash maydoni qaysi?
- `<input type="paint">`
+ `<input type="color">`
- `<input type="rgb">`
- `<color>`

? Tugma formani boshqa manzilga yuborishi uchun?
- `action` atributi tugmada
+ `formaction` atributi tugmada
- `target` atributi tugmada
- Buning iloji yo'q
```

## Topshiriqlar

### 1. Ro'yxatdan o'tish maydonlari · Oson

To'rtta maydon yozing: ism (`text`), email, telefon (`tel`) va parol. Har birida `label`, `name` va `placeholder`.

```solution html
<form>
  <label for="i1">Ism:</label><br>
  <input type="text" id="i1" name="ism" placeholder="Aziza"><br>
  <label for="i2">Email:</label><br>
  <input type="email" id="i2" name="email" placeholder="aziza@example.uz"><br>
  <label for="i3">Telefon:</label><br>
  <input type="tel" id="i3" name="tel" placeholder="+998 90 123 45 67"><br>
  <label for="i4">Parol:</label><br>
  <input type="password" id="i4" name="parol" placeholder="Kamida 8 belgi">
</form>
```

### 2. Baho berish · Oson

«Darsni baholang» savoli va 1 dan 5 gacha radio tugmalar yozing. 5 boshidan tanlangan bo'lsin.

```solution html
<form>
  <p>Darsni baholang:</p>
  <input type="radio" id="b1" name="baho" value="1"><label for="b1">1</label>
  <input type="radio" id="b2" name="baho" value="2"><label for="b2">2</label>
  <input type="radio" id="b3" name="baho" value="3"><label for="b3">3</label>
  <input type="radio" id="b4" name="baho" value="4"><label for="b4">4</label>
  <input type="radio" id="b5" name="baho" value="5" checked><label for="b5">5</label>
</form>
```

### 3. Sayohat buyurtmasi · O'rtacha

Forma yozing:

* jo'nash sanasi (`date`), eng erta sana `2027-01-01`;
* yo'lovchilar soni (`number`, 1–6, boshlang'ich qiymat 1);
* qo'shimcha xizmatlar — 3 ta checkbox;
* «Yuborish» tugmasi.

```solution html
<form>
  <label for="s1">Jo'nash sanasi:</label>
  <input type="date" id="s1" name="sana" min="2027-01-01"><br><br>
  <label for="s2">Yo'lovchilar soni:</label>
  <input type="number" id="s2" name="soni" min="1" max="6" value="1"><br><br>
  <p>Qo'shimcha xizmatlar:</p>
  <input type="checkbox" id="x1" name="xizmat" value="ovqat"><label for="x1">Ovqat</label><br>
  <input type="checkbox" id="x2" name="xizmat" value="sugurta"><label for="x2">Sug'urta</label><br>
  <input type="checkbox" id="x3" name="xizmat" value="gid"><label for="x3">Gid</label><br><br>
  <button type="submit">Yuborish</button>
</form>
```

### 4. Profil sozlamalari · O'rtacha

Forma yozing: login (`readonly`, qiymati «aziza13»), laqab (`maxlength="15"`), mavzu rangi (`color`), shrift o'lchami (`range` 12–24, qadam 2), profil rasmi (`file`, faqat rasm), yashirin maydon `foydalanuvchi_id`. Forma `post` va fayl uchun to'g'ri `enctype` bilan.

```solution html
<form method="post" enctype="multipart/form-data">
  <label for="p1">Login:</label>
  <input type="text" id="p1" name="login" value="aziza13" readonly><br><br>
  <label for="p2">Laqab:</label>
  <input type="text" id="p2" name="laqab" maxlength="15"><br><br>
  <label for="p3">Mavzu rangi:</label>
  <input type="color" id="p3" name="rang" value="#7c3aed"><br><br>
  <label for="p4">Shrift o'lchami:</label>
  <input type="range" id="p4" name="shrift" min="12" max="24" step="2" value="16"><br><br>
  <label for="p5">Profil rasmi:</label>
  <input type="file" id="p5" name="rasm" accept="image/*"><br><br>
  <input type="hidden" name="foydalanuvchi_id" value="42">
  <button type="submit">Saqlash</button>
</form>
```

### 5. Ikki tugmali forma · Qiyin

Maqola formasini yozing (`action="/chop"`, `method="post"`):

* sarlavha (`text`, `required`);
* matn — `textarea`;
* sana — `date`;
* uchta tugma: «Chop etish» (oddiy yuborish), «Qoralama» (`/qoralama` ga, tekshiruvsiz), «Ko'rish» (`get` bilan, yangi yorliqda);
* forma tashqarisida «Teglar» maydoni, `form` atributi bilan shu formaga tegishli.

```solution html
<form id="maqola" action="/chop" method="post">
  <label for="m-sar">Sarlavha:</label><br>
  <input type="text" id="m-sar" name="sarlavha" required><br>
  <label for="m-mat">Matn:</label><br>
  <textarea id="m-mat" name="matn" rows="4"></textarea><br>
  <label for="m-san">Sana:</label>
  <input type="date" id="m-san" name="sana"><br><br>
  <button type="submit">Chop etish</button>
  <button type="submit" formaction="/qoralama" formnovalidate>Qoralama</button>
  <button type="submit" formmethod="get" formtarget="_blank">Ko'rish</button>
</form>
<label for="m-teg">Teglar:</label>
<input type="text" id="m-teg" name="teglar" form="maqola">
```
