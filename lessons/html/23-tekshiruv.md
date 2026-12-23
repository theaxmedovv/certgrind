---
title: Formani tekshirish, progress va meter
part: formalar
summary: Brauzer tekshiruvi — required, minlength, maxlength, min, max, pattern, type; xato xabarlari; :valid va :invalid uslublari; novalidate; server tekshiruvi; progress — jarayon; meter — o'lchov
minutes: 30
w3s: html_form_validation html_progress_meter
---

Forma yuborilishidan oldin brauzer maydonlarni tekshira oladi: majburiy maydon to'ldirilganmi, email to'g'ri yozilganmi, son chegarada turibdimi. Bu HTML atributlari bilan, JavaScript'siz qilinadi. Darsning ikkinchi qismida jarayon va o'lchovni ko'rsatadigan `<progress>` va `<meter>` o'rganiladi.

## Qoidalar

1. `required` — maydon bo'sh bo'lsa, forma yuborilmaydi.
2. `minlength` va `maxlength` — matn uzunligi; `min` va `max` — son yoki sana chegarasi.
3. `type="email"`, `type="url"`, `type="number"` — qiymat turini o'zi tekshiradi.
4. `pattern` — qiymat namunasi (muntazam ifoda): `pattern="[0-9]{5}"` — aniq 5 ta raqam. Namuna nimaligini `title` da yozing.
5. Brauzer tekshiruvi foydalanuvchi uchun qulaylik, xavfsizlik emas: ma'lumot **serverda ham** tekshirilishi shart.
6. `<progress>` — vazifa qancha bajarilgani (yuklash, test); `<meter>` — chegarali o'lchov (disk to'lishi, baho).

## Majburiy maydon va uzunlik

```html
<form>
  <label for="v1">Ism (majburiy, 2–20 belgi):</label><br>
  <input type="text" id="v1" name="ism" required minlength="2" maxlength="20"><br><br>
  <label for="v2">Email (majburiy):</label><br>
  <input type="email" id="v2" name="email" required><br><br>
  <label for="v3">Yosh (7–18):</label><br>
  <input type="number" id="v3" name="yosh" min="7" max="18"><br><br>
  <button type="submit">Yuborish</button>
</form>
<p>Maydonlarni bo'sh qoldirib yoki noto'g'ri to'ldirib «Yuborish» ni bosing.</p>
```

Brauzer birinchi noto'g'ri maydonni ko'rsatib, xato xabarini chiqaradi. Xabar matni brauzer tiliga bog'liq.

## pattern — namuna bo'yicha tekshirish

`pattern` qiymatning shaklini belgilaydi:

| Namuna | Ma'nosi | To'g'ri | Noto'g'ri |
|---|---|---|---|
| `[0-9]{5}` | Aniq 5 ta raqam | `10001` | `1000`, `ab123` |
| `[A-Za-z]{3,}` | Kamida 3 ta lotin harfi | `Ali` | `Al`, `Ali1` |
| `[0-9]{2}-[0-9]{3}` | 2 raqam, chiziqcha, 3 raqam | `90-123` | `90123` |
| `[a-z0-9_]{4,12}` | 4–12 ta kichik harf, raqam yoki `_` | `aziza_13` | `Aziza` |

* `[0-9]` — bitta raqam, `[a-z]` — bitta kichik harf;
* `{5}` — aniq 5 marta, `{3,}` — kamida 3 marta, `{4,12}` — 4 dan 12 gacha.

```html
<form>
  <label for="p1">Pochta indeksi (5 raqam):</label><br>
  <input type="text" id="p1" name="indeks" pattern="[0-9]{5}" title="Aniq 5 ta raqam, masalan 10001"><br><br>
  <label for="p2">Login (4–12 ta kichik harf, raqam yoki _):</label><br>
  <input type="text" id="p2" name="login" pattern="[a-z0-9_]{4,12}" title="4–12 belgi: a–z, 0–9 yoki _" required><br><br>
  <button type="submit">Tekshirish</button>
</form>
```

`title` dagi matn xato xabariga qo'shiladi — foydalanuvchi nima yozish kerakligini biladi.

## Tekshiruv uslublari: :valid va :invalid

CSS bilan to'g'ri va noto'g'ri maydonlarni ajratib ko'rsatish mumkin:

```html
<style>
  input { padding: 6px; border: 2px solid #94a3b8; border-radius: 4px; }
  input:valid { border-color: #16a34a; }
  input:invalid { border-color: #dc2626; }
  input:focus { outline: none; box-shadow: 0 0 0 3px #bfdbfe; }
</style>
<form>
  <label for="u1">Email:</label><br>
  <input type="email" id="u1" name="email" required placeholder="ism@example.uz"><br><br>
  <label for="u2">Yosh (7–18):</label><br>
  <input type="number" id="u2" name="yosh" min="7" max="18" value="25">
</form>
<p>Email yozing: chegara qizildan yashilga o'tadi. Yoshni 7–18 oralig'iga to'g'rilang.</p>
```

* `:valid` — qiymat hamma shartlarga mos;
* `:invalid` — biror shart bajarilmagan (bo'sh `required` maydon ham);
* `:required` va `:optional` — majburiy va ixtiyoriy maydonlar.

`:invalid` sahifa ochilishi bilan ishlaydi, shuning uchun bo'sh majburiy maydonlar darhol qizil bo'ladi. Yangi brauzerlarda buning o'rniga `:user-invalid` bor: u foydalanuvchi maydonni o'zgartirgandan keyingina ishlaydi.

### novalidate

`novalidate` formaning brauzer tekshiruvini o'chiradi (masalan, tekshiruvni o'zingiz JavaScript bilan yozsangiz):

```htm
<form novalidate>
  <input type="email" name="email" required>
  <button type="submit">Tekshiruvsiz yuborish</button>
</form>
```

## Server tekshiruvi

Brauzer tekshiruvini aylanib o'tish oson: atributni F12 da o'chirish, eski brauzer yoki forma o'rniga dastur bilan so'rov yuborish. Shuning uchun:

| Brauzerda (HTML) | Serverda |
|---|---|
| Foydalanuvchiga xatoni tez ko'rsatadi | Ma'lumotni haqiqatan himoya qiladi |
| Ixtiyoriy, qulaylik uchun | **Majburiy** |
| `required`, `pattern`, `type` | Python, PHP va boshqa tillarda |

## progress — jarayon

`<progress>` vazifa qancha bajarilganini ko'rsatadi. `value` — bajarilgan qism, `max` — jami:

```html
<label for="yuklash">Fayl yuklanmoqda:</label>
<progress id="yuklash" value="32" max="100">32%</progress>
<br><br>
<label for="test">Test: 7 ta savoldan 5 tasi bajarildi</label>
<progress id="test" value="5" max="7">5/7</progress>
<br><br>
<label for="nomalum">Kutilmoqda:</label>
<progress id="nomalum">Yuklanmoqda...</progress>
```

* `value` bo'lmasa — jarayon qancha davom etishi noma'lum, chiziq harakatlanadi;
* teglar orasidagi matn — eski brauzerlar uchun.

## meter — o'lchov

`<meter>` ma'lum chegaradagi qiymatni ko'rsatadi: disk to'lishi, harorat, baho. U jarayon emas — shuning uchun yuklash uchun `<progress>` ishlatiladi.

```html
<label for="disk">Disk C:</label>
<meter id="disk" value="0.6">60%</meter> 60%
<br><br>
<label for="baho">Baho:</label>
<meter id="baho" min="0" max="5" low="3" high="4" optimum="5" value="2">2</meter> 2 / 5
<br><br>
<label for="baho2">Baho:</label>
<meter id="baho2" min="0" max="5" low="3" high="4" optimum="5" value="5">5</meter> 5 / 5
```

| Atribut | Ma'nosi |
|---|---|
| `min`, `max` | Chegaralar (odatiy 0 va 1) |
| `value` | Joriy qiymat |
| `low`, `high` | «Past» va «yuqori» chegaralar |
| `optimum` | Eng yaxshi qiymat |

Brauzer rangni shu atributlarga qarab tanlaydi: qiymat `optimum` ga yaqin bo'lsa — yashil, uzoq bo'lsa — sariq yoki qizil.

## Nima qilish kerak

1. Aloqa formangizdagi ism va email maydonlariga `required` qo'shing.
2. Ismga `minlength="2"` va `maxlength="30"` bering.
3. Telefon maydoniga `pattern` va tushuntiruvchi `title` yozing.
4. CSS bilan to'g'ri maydonlarga yashil, noto'g'rilarga qizil chegara bering.
5. Sahifangizga `<progress>` bilan «Kurs: 26 ta darsdan 23 tasi» ko'rsatkichini qo'shing.

## O'zingizni tekshiring

```quiz
? Maydonni majburiy qilish uchun qaysi atribut?
- `needed`
+ `required`
- `must`
- `validate`

? `pattern="[0-9]{4}"` qaysi qiymatni qabul qiladi?
- `abc1`
- `123`
+ `2026`
- `12345`

? Qaysi CSS selektor noto'g'ri to'ldirilgan maydonni tanlaydi?
- `input:error`
- `input:wrong`
+ `input:invalid`
- `input:false`

? Brauzer tekshiruvi bo'lsa, serverda tekshirish kerakmi?
- Yo'q, brauzer tekshiruvi yetarli
+ Ha, doim kerak — brauzer tekshiruvini aylanib o'tish mumkin
- Faqat parol uchun
- Faqat GET formalarda

? Fayl yuklanishini ko'rsatish uchun qaysi teg?
+ `<progress>`
- `<meter>`
- `<range>`
- `<output>`

? `<meter>` da eng yaxshi qiymat qaysi atributda?
- `high`
- `max`
+ `optimum`
- `best`
```

## Topshiriqlar

### 1. Majburiy maydonlar · Oson

Forma yozing: ism (majburiy, kamida 2 belgi), email (majburiy) va «Yuborish» tugmasi.

```solution html
<form>
  <label for="t1">Ism:</label><br>
  <input type="text" id="t1" name="ism" required minlength="2"><br>
  <label for="t2">Email:</label><br>
  <input type="email" id="t2" name="email" required><br><br>
  <button type="submit">Yuborish</button>
</form>
```

### 2. Progress · Oson

Uchta `<progress>` yozing: «HTML kursi» 26 tadan 26, «CSS kursi» 36 tadan 10, «Python kursi» 40 tadan 0. Har biri `label` bilan.

```solution html
<label for="k1">HTML kursi:</label>
<progress id="k1" value="26" max="26">26/26</progress><br>
<label for="k2">CSS kursi:</label>
<progress id="k2" value="10" max="36">10/36</progress><br>
<label for="k3">Python kursi:</label>
<progress id="k3" value="0" max="40">0/40</progress>
```

### 3. Telefon raqami · O'rtacha

Telefon maydoni yozing: format `90-123-45-67` (2 raqam, chiziqcha, 3 raqam, chiziqcha, 2 raqam, chiziqcha, 2 raqam). `pattern`, `title` va `placeholder` bilan, majburiy.

```solution html
<form>
  <label for="tel">Telefon:</label><br>
  <input type="tel" id="tel" name="tel" required
         pattern="[0-9]{2}-[0-9]{3}-[0-9]{2}-[0-9]{2}"
         title="Format: 90-123-45-67"
         placeholder="90-123-45-67">
  <button type="submit">Yuborish</button>
</form>
```

### 4. Rangli tekshiruv · O'rtacha

Login formasini yozing: login (`pattern="[a-z0-9_]{4,12}"`, majburiy) va parol (majburiy, kamida 8 belgi). CSS: to'g'ri maydon foni `#f0fdf4` va yashil chegara, noto'g'ri maydon foni `#fef2f2` va qizil chegara.

```solution html
<style>
  input { padding: 6px; border: 2px solid gray; }
  input:valid { background-color: #f0fdf4; border-color: #16a34a; }
  input:invalid { background-color: #fef2f2; border-color: #dc2626; }
</style>
<form>
  <label for="l1">Login:</label><br>
  <input type="text" id="l1" name="login" required pattern="[a-z0-9_]{4,12}" title="4–12 belgi: a–z, 0–9 yoki _"><br>
  <label for="l2">Parol:</label><br>
  <input type="password" id="l2" name="parol" required minlength="8"><br><br>
  <button type="submit">Kirish</button>
</form>
```

### 5. Olimpiadaga ro'yxat · Qiyin

Ro'yxatdan o'tish formasini yozing:

* ism va familiya — majburiy, 2–30 belgi;
* sinf — `number`, 5–11, majburiy;
* email — majburiy;
* maktab raqami — `pattern="[0-9]{1,3}"`, `title` bilan;
* «Qoidalar bilan tanishdim» — majburiy checkbox;
* CSS: noto'g'ri maydonlar qizil chegarali;
* forma ostida `<meter>`: «Joylar: 30 tadan 24 tasi band» (`low="20" high="27" optimum="10"`).

```solution html
<style>
  input:invalid { border: 2px solid #dc2626; }
</style>
<form action="/olimpiada" method="post">
  <label for="o1">Ism:</label><br>
  <input type="text" id="o1" name="ism" required minlength="2" maxlength="30"><br>
  <label for="o2">Familiya:</label><br>
  <input type="text" id="o2" name="familiya" required minlength="2" maxlength="30"><br>
  <label for="o3">Sinf:</label><br>
  <input type="number" id="o3" name="sinf" required min="5" max="11"><br>
  <label for="o4">Email:</label><br>
  <input type="email" id="o4" name="email" required><br>
  <label for="o5">Maktab raqami:</label><br>
  <input type="text" id="o5" name="maktab" pattern="[0-9]{1,3}" title="1 dan 3 tagacha raqam, masalan 45"><br><br>
  <input type="checkbox" id="o6" name="rozi" required>
  <label for="o6">Qoidalar bilan tanishdim</label><br><br>
  <button type="submit">Ro'yxatdan o'tish</button>
</form>
<p>
  <label for="joylar">Joylar:</label>
  <meter id="joylar" min="0" max="30" low="20" high="27" optimum="10" value="24">24/30</meter> 30 tadan 24 tasi band
</p>
```
