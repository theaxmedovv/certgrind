---
title: style atributi va matnni formatlash
part: asoslar
summary: style atributi — color, background-color, font-family, font-size, text-align; formatlash teglari — b, strong, i, em, mark, small, del, ins, sub, sup
minutes: 25
w3s: html_styles html_formatting
---

`style` atributi elementning ko'rinishini o'zgartiradi: rang, shrift, o'lcham, tekislash. Formatlash teglari esa matnning bir qismiga ma'no beradi: muhim, ta'kidlangan, o'chirilgan va hokazo.

## Qoidalar

1. `style` atributi shunday yoziladi: `style="xususiyat: qiymat;"`. Bir nechta xususiyat nuqtali vergul bilan ajratiladi.
2. Matn rangi — `color`, fon rangi — `background-color`, shrift — `font-family`, o'lcham — `font-size`, tekislash — `text-align`.
3. `<b>` va `<strong>` ikkalasi ham qalin ko'rsatadi, lekin `<strong>` matn **muhim** ekanini bildiradi.
4. `<i>` va `<em>` ikkalasi ham kursiv ko'rsatadi, lekin `<em>` matnni **ta'kidlaydi** (ekran o'qish dasturi uni urg'u bilan o'qiydi).
5. Faqat ko'rinish uchun emas, ma'no uchun teg tanlang: muhim gap — `<strong>`, ta'kid — `<em>`, o'chirilgan — `<del>`.
6. Ko'p elementga bir xil ko'rinish berish uchun `style` atributi emas, CSS fayl ishlatiladi (keyingi darslar).

## style atributi

```html
<p style="color: red;">Qizil matn.</p>
<p style="background-color: yellow;">Sariq fonli matn.</p>
<p style="font-family: 'Courier New';">Courier New shrifti.</p>
<p style="font-size: 24px;">24 pikselli matn.</p>
<p style="text-align: center;">Markazga tekislangan matn.</p>
<p style="color: white; background-color: darkblue; font-size: 20px;">Bir nechta xususiyat birga.</p>
```

Bu yerda:

* `color` — matn rangi;
* `background-color` — element foni rangi;
* `font-family` — shrift nomi (nomida probel bo'lsa, tirnoqqa olinadi);
* `font-size` — matn o'lchami;
* `text-align` — tekislash: `left`, `center`, `right`.

Butun sahifa foni uchun `style` atributi `<body>` ga yoziladi:

```html
<body style="background-color: lightblue;">
  <h1 style="color: navy;">Sahifa sarlavhasi</h1>
  <p>Butun sahifa foni och ko'k.</p>
</body>
```

## Formatlash teglari

| Teg | Nima qiladi |
|---|---|
| `<b>` | Qalin matn (qo'shimcha ma'nosiz) |
| `<strong>` | Muhim matn (qalin ko'rinadi) |
| `<i>` | Kursiv matn: atama, chet so'z, o'y |
| `<em>` | Ta'kidlangan matn (kursiv ko'rinadi) |
| `<mark>` | Belgilangan (sariq fonli) matn |
| `<small>` | Kichik matn |
| `<del>` | O'chirilgan matn (ustidan chiziladi) |
| `<ins>` | Qo'shilgan matn (tagiga chiziladi) |
| `<sub>` | Pastki indeks: H<sub>2</sub>O |
| `<sup>` | Yuqori indeks: x<sup>2</sup> |

```html
<p>Bu <b>qalin</b> va bu <strong>muhim</strong> matn.</p>
<p>Bu <i>kursiv</i> va bu <em>ta'kidlangan</em> matn.</p>
<p>Bugun <mark>imtihon</mark> bor.</p>
<p><small>Kichik izoh matni.</small></p>
<p>Narxi: <del>50 000</del> <ins>35 000</ins> so'm.</p>
<p>Suv formulasi: H<sub>2</sub>O. Kvadrat: 5<sup>2</sup> = 25.</p>
```

### b va strong farqi

Ko'rinishi bir xil, farqi ma'nosida. Ekran o'qish dasturlari va qidiruv tizimlari `<strong>` va `<em>` ni muhim deb tushunadi:

```html
<p><strong>Diqqat!</strong> Dars soat 9:00 da boshlanadi.</p>
<p>Mahsulot nomi: <b>Olma sharbati</b>.</p>
<p>Men buni <em>bugun</em> qilishim kerak, ertaga emas.</p>
<p>Kitob nomi: <i>O'tkan kunlar</i>.</p>
```

## Nima qilish kerak

1. Sahifangizdagi asosiy sarlavhaga `style` bilan rang va markazga tekislash bering.
2. `<body>` ga `style` bilan och fon rangi bering.
3. Bitta muhim gapni `<strong>`, bitta ta'kidlangan so'zni `<em>` bilan belgilang.
4. Bir paragrafda `<mark>` bilan kalit so'zni belgilang.
5. Formulani `<sub>` yoki `<sup>` bilan yozing (masalan, CO<sub>2</sub> yoki 10<sup>3</sup>).

## O'zingizni tekshiring

```quiz
? Matn rangini o'zgartiradigan xususiyat qaysi?
+ `color`
- `background-color`
- `font-color`
- `text-color`

? `style` atributida bir nechta xususiyat qanday ajratiladi?
- Vergul bilan
+ Nuqtali vergul `;` bilan
- Probel bilan
- Har biri alohida `style` da

? Muhim matnni belgilash uchun qaysi teg to'g'ri?
- `<b>`
+ `<strong>`
- `<big>`
- `<mark>`

? H<sub>2</sub>O dagi 2 raqami qaysi teg bilan yoziladi?
- `<sup>`
+ `<sub>`
- `<small>`
- `<del>`

? Narxning ustidan chizish (eski narx) uchun qaysi teg?
- `<ins>`
- `<mark>`
+ `<del>`
- `<s2>`

? Matnni markazga tekislash qanday yoziladi?
- `style="align: middle;"`
+ `style="text-align: center;"`
- `style="center: true;"`
- `<center-text>`
```

## Topshiriqlar

### 1. Rangli sarlavha · Oson

Sarlavha `h1` yozing: matni oq, foni yashil (`green`), markazga tekislangan.

```solution html
<h1 style="color: white; background-color: green; text-align: center;">Bizning sinf</h1>
```

### 2. Formulalar · Oson

Uchta formulani yozing: suv (H₂O), karbonat angidrid (CO₂) va 2³ = 8. Indekslar uchun `<sub>` va `<sup>` ishlating.

```solution html
<p>Suv: H<sub>2</sub>O</p>
<p>Karbonat angidrid: CO<sub>2</sub></p>
<p>2<sup>3</sup> = 8</p>
```

### 3. Chegirma e'loni · O'rtacha

Do'kon e'lonini yozing: «Diqqat!» so'zi muhim (`strong`), eski narx o'chirilgan (`del`), yangi narx qo'shilgan (`ins`), «faqat bugun» belgilangan (`mark`), oxirida kichik izoh (`small`).

```solution html
<p><strong>Diqqat!</strong> Ryukzak narxi: <del>200 000</del> <ins>150 000</ins> so'm — <mark>faqat bugun</mark>.</p>
<p><small>Chegirma boshqa aksiyalar bilan qo'shilmaydi.</small></p>
```

### 4. Ma'noli teglar · O'rtacha

Quyidagi matnda hamma narsa `<b>` va `<i>` bilan yozilgan. Ma'nosiga qarab almashtiring: ogohlantirish — `strong`, urg'u — `em`, kitob nomi `i` bo'lib qolsin.

```html
<p><b>Ogohlantirish:</b> kutubxonaga kitobni <i>o'z vaqtida</i> qaytaring.</p>
<p>Bu haftaning kitobi: <i>Sariq devni minib</i>.</p>
```

```solution html
<p><strong>Ogohlantirish:</strong> kutubxonaga kitobni <em>o'z vaqtida</em> qaytaring.</p>
<p>Bu haftaning kitobi: <i>Sariq devni minib</i>.</p>
```

### 5. Gazeta maqolasi · Qiyin

Sahifa yozing:

* `<body>` foni `#f5f5dc` (beige);
* `h1` sarlavha: `font-family: Georgia`, markazda, to'q ko'k (`navy`);
* sarlavha ostida kichik matn (`small`) — sana;
* ikkita paragraf: birinchisida bitta `strong` va bitta `mark`, ikkinchisida formula (`sup` yoki `sub`);
* oxirgi paragraf o'ngga tekislangan, `font-size: 14px`, kursiv (`em`) bilan muallif ismi.

```solution html
<body style="background-color: #f5f5dc;">
  <h1 style="font-family: Georgia; text-align: center; color: navy;">Maktabda fan haftaligi</h1>
  <p style="text-align: center;"><small>22-dekabr, 2026</small></p>
  <p>Fan haftaligida <strong>barcha sinflar</strong> qatnashdi. Eng qiziq tajriba <mark>vulqon modeli</mark> bo'ldi.</p>
  <p>7-sinf o'quvchilari H<sub>2</sub>O va CO<sub>2</sub> molekulalari modelini yasadi.</p>
  <p style="text-align: right; font-size: 14px;">Muallif: <em>Madina Aliyeva</em></p>
</body>
```
