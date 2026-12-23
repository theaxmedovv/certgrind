---
title: HTML bilan tanishuv
part: asoslar
summary: HTML nima, HTML hujjatning tuzilishi, element nima, brauzer HTML'ni qanday ko'rsatadi, muharrir va birinchi sahifa
minutes: 20
w3s: html_intro html_editors html_basic
---

HTML (HyperText Markup Language) — veb sahifalarning tuzilishini yozadigan belgilash tili. U sahifada nima borligini aytadi: sarlavha, paragraf, havola, rasm va hokazo. HTML dasturlash tili emas: unda hisob-kitob va shartlar yo'q, faqat belgilar (teglar) bor.

## Qoidalar

1. HTML hujjat `<!DOCTYPE html>` qatori bilan boshlanadi. U brauzerga bu HTML5 hujjat ekanini bildiradi.
2. Butun sahifa `<html>` elementi ichida bo'ladi. Uning ichida ikki qism bor: `<head>` (sahifa haqida ma'lumot) va `<body>` (ko'rinadigan mazmun).
3. Ko'pchilik elementlar ochiluvchi va yopiluvchi teg bilan yoziladi: `<p>Matn</p>`. Yopiluvchi tegda `/` belgisi bor.
4. Brauzer teglarni ko'rsatmaydi — ularni o'qib, mazmunni qanday ko'rsatishni hal qiladi.
5. Teg nomlari kichik harflar bilan yoziladi: `<p>`, `<h1>`, `<body>`.
6. HTML fayl `.html` kengaytmasi bilan, **UTF-8** kodlashda saqlanadi. Bosh sahifa odatda `index.html` deb nomlanadi.

## HTML hujjatning tuzilishi

Eng oddiy to'liq HTML sahifa:

```html
<!DOCTYPE html>
<html>
<head>
  <title>Sahifa sarlavhasi</title>
</head>
<body>
  <h1>Mening birinchi sarlavham</h1>
  <p>Mening birinchi paragrafim.</p>
</body>
</html>
```

Bu yerda:

* `<!DOCTYPE html>` — hujjat turi: HTML5;
* `<html>` — sahifaning eng tashqi (ildiz) elementi;
* `<head>` — sahifa haqidagi ma'lumot, u sahifada ko'rinmaydi;
* `<title>` — brauzer yorlig'ida (tab) ko'rinadigan sarlavha;
* `<body>` — sahifada ko'rinadigan hamma narsa;
* `<h1>` — katta sarlavha, `<p>` — paragraf.

Natija oynasida faqat `<body>` ichidagi narsalar ko'rinadi. Kodni o'zgartiring: sarlavha matnini almashtiring.

## Element nima

Element — ochiluvchi teg, mazmun va yopiluvchi tegdan iborat:

```text
<h1>Mening sarlavham</h1>
 │        │          │
 │        │          └── yopiluvchi teg
 │        └── mazmun
 └── ochiluvchi teg
```

Ba'zi elementlarda mazmun bo'lmaydi, ular yopilmaydi. Masalan, `<br>` — yangi qatorga o'tkazadi:

```html
<p>Birinchi qator<br>Ikkinchi qator</p>
<p>Bu paragraf.</p>
```

## Brauzer HTML'ni qanday ko'rsatadi

Brauzer (Chrome, Firefox, Edge) HTML faylni o'qiydi va teglarga qarab sahifani chizadi. Masalan, `<h1>` ni katta va qalin, `<p>` ni oddiy matn qilib ko'rsatadi. Teglar ichidagi ortiqcha bo'shliq va yangi qatorlar e'tiborga olinmaydi:

```html
<h1>Sarlavha</h1>
<p>Bu     so'zlar      orasida
ko'p bo'shliq    va yangi qator bor, lekin brauzer ularni bitta bo'shliq qilib ko'rsatadi.</p>
<h2>Kichikroq sarlavha</h2>
<p>Yana bir paragraf.</p>
```

## HTML qayerda yoziladi

HTML yozish uchun oddiy matn muharriri yetarli:

| Muharrir | Qayerda | Izoh |
|---|---|---|
| Notepad | Windows | Oddiy, hamma kompyuterda bor |
| TextEdit | macOS | Sozlamada «oddiy matn» rejimini tanlang |
| VS Code | Windows, macOS, Linux | Bepul, kodni rangli ko'rsatadi, eng ko'p ishlatiladi |

Birinchi sahifani yaratish tartibi:

1. Muharrirni oching va yuqoridagi to'liq HTML kodni yozing.
2. Faylni `index.html` nomi bilan, kodlashni **UTF-8** qilib saqlang.
3. Faylni ikki marta bosing — u brauzerda ochiladi.
4. Kodni o'zgartirsangiz, faylni saqlang va brauzerda sahifani yangilang (**F5**).

!!! tip "Sahifa kodini ko'rish"
    Istalgan saytda sichqonchaning o'ng tugmasini bosib **«Sahifa kodini ko'rish»** (View page source) ni tanlang yoki **Ctrl+U** ni bosing — sahifaning HTML kodi ochiladi. **F12** esa ishlab chiquvchi vositalarini (DevTools) ochadi.

## Nima qilish kerak

1. Kompyuteringizda VS Code yoki Notepad'ni oching.
2. `mening-saytim` papkasini yarating va uning ichida `index.html` faylini yarating.
3. Faylga to'liq HTML tuzilmasini yozing: `<!DOCTYPE html>`, `<html>`, `<head>`, `<title>`, `<body>`.
4. `<body>` ichiga bitta `<h1>` sarlavha va ikkita `<p>` paragraf yozing.
5. Faylni saqlang va brauzerda oching. **Ctrl+U** bilan uning kodini ko'ring.

## O'zingizni tekshiring

```quiz
? HTML nima?
- Dasturlash tili
+ Veb sahifa tuzilishini yozadigan belgilash tili
- Rasm chizish dasturi
- Brauzer nomi

? Sahifada ko'rinadigan mazmun qaysi element ichida yoziladi?
- `<head>`
- `<title>`
+ `<body>`
- `<!DOCTYPE>`

? `<title>` ichidagi matn qayerda ko'rinadi?
- Sahifaning eng tepasida, katta harflar bilan
+ Brauzer yorlig'ida (tab)
- Sahifaning pastida
- Hech qayerda

? Yopiluvchi teg qaysi?
- `<p>`
+ `</p>`
- `<p/>`
- `<\p>`

? `<!DOCTYPE html>` nima uchun yoziladi?
- Sahifaga sarlavha qo'yish uchun
+ Brauzerga hujjat HTML5 ekanini bildirish uchun
- Rasm qo'shish uchun
- Matnni qalin qilish uchun

? HTML fayl qanday kengaytma bilan saqlanadi?
- `.txt`
- `.doc`
+ `.html`
- `.exe`
```

## Topshiriqlar

### 1. Birinchi sahifa · Oson

To'liq HTML sahifa yozing: yorliqdagi sarlavha «Mening sahifam», sahifada «Salom, dunyo!» sarlavhasi (`h1`) va bitta paragraf.

```solution html
<!DOCTYPE html>
<html>
<head>
  <title>Mening sahifam</title>
</head>
<body>
  <h1>Salom, dunyo!</h1>
  <p>Bu mening birinchi veb sahifam.</p>
</body>
</html>
```

### 2. O'zim haqimda · Oson

Sahifaga ismingizni sarlavha (`h1`) qilib yozing, ostiga ikkita paragraf: biri yoshingiz va maktabingiz haqida, ikkinchisi sevimli mashg'ulotingiz haqida.

```html
<h1>Ismingiz</h1>
```

```solution html
<h1>Aziza Karimova</h1>
<p>Men 13 yoshdaman, 7-sinfda o'qiyman.</p>
<p>Bo'sh vaqtimda kitob o'qiyman va rasm chizaman.</p>
```

### 3. Xatoni toping · O'rtacha

Quyidagi kodda uchta xato bor: teg yopilmagan, yopiluvchi teg noto'g'ri yozilgan va `<title>` noto'g'ri joyda. Xatolarni tuzating.

```html
<!-- Bu kodda xato bor: uni tuzating -->
<!DOCTYPE html>
<html>
<head>
</head>
<body>
  <title>Kundalik</title>
  <h1>Bugungi kun
  <p>Bugun maktabda HTML'ni o'rgandik.<p>
</body>
</html>
```

```solution html
<!DOCTYPE html>
<html>
<head>
  <title>Kundalik</title>
</head>
<body>
  <h1>Bugungi kun</h1>
  <p>Bugun maktabda HTML'ni o'rgandik.</p>
</body>
</html>
```

### 4. She'r · O'rtacha

To'rt qatorli she'rni bitta paragrafga yozing. Har bir qator yangi qatordan boshlansin (`<br>`). She'r ustida uning nomi sarlavha bo'lsin.

```solution html
<h1>Vatan</h1>
<p>
  Vatan — ona yurtim,<br>
  Bog'larim, dalalarim.<br>
  Senda o'sdim, ulg'aydim,<br>
  Seni sevar bolalaring.
</p>
```

### 5. Kundalik sahifasi · Qiyin

To'liq HTML hujjat yozing:

* yorliqdagi sarlavha: «Kundalik — 1-kun»;
* sahifada asosiy sarlavha `h1` va ikkita kichik sarlavha `h2`: «Ertalab» va «Kechqurun»;
* har bir `h2` ostida bittadan paragraf;
* «Kechqurun» paragrafida kamida ikki qator, `<br>` bilan.

```solution html
<!DOCTYPE html>
<html>
<head>
  <title>Kundalik — 1-kun</title>
</head>
<body>
  <h1>Mening kundaligim</h1>
  <h2>Ertalab</h2>
  <p>Soat 7 da turdim, nonushta qildim va maktabga bordim.</p>
  <h2>Kechqurun</h2>
  <p>Uy vazifasini bajardim.<br>Keyin birinchi veb sahifamni yaratdim.</p>
</body>
</html>
```
