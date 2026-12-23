---
title: HTML va CSS — uslub berishning uch usuli
part: asoslar
summary: CSS nima; inline (style atributi), ichki (style tegi) va tashqi (link) CSS; qaysi uslub ustun turadi; color, font-family, font-size, border, padding, margin
minutes: 25
w3s: html_css
---

CSS (Cascading Style Sheets) — sahifaning ko'rinishini belgilaydigan til: ranglar, shriftlar, o'lchamlar, joylashuv. HTML sahifada **nima** borligini aytadi, CSS esa uning **qanday** ko'rinishini.

## Qoidalar

1. CSS'ni HTML'ga uch usulda qo'shish mumkin: **inline** (`style` atributi), **ichki** (`<head>` dagi `<style>` tegi) va **tashqi** (`<link>` orqali ulangan `.css` fayl).
2. CSS qoidasi: `selektor { xususiyat: qiymat; }`. Selektor — qaysi elementlarga, xususiyat — nimani o'zgartirish.
3. Ichki va tashqi CSS bir xil elementlarning hammasiga birdaniga ta'sir qiladi; inline faqat bitta elementga.
4. Bir xil xususiyat bir nechta joyda berilsa, elementga eng yaqini ustun turadi: inline > ichki/tashqi (keyin yozilgani) > brauzer uslubi.
5. Katta saytlarda tashqi CSS ishlatiladi: bitta faylni o'zgartirib, butun saytning ko'rinishini o'zgartirish mumkin.
6. `<link>` va `<style>` teglari `<head>` ichida yoziladi.

## Inline CSS

Inline CSS — `style` atributi. U faqat shu bitta elementga ta'sir qiladi:

```html
<h1 style="color: blue;">Ko'k sarlavha</h1>
<p style="color: red;">Qizil paragraf.</p>
<p>Oddiy paragraf — unga uslub berilmagan.</p>
```

Kamchiligi: 20 ta paragrafni qizil qilish uchun 20 marta `style` yozish kerak.

## Ichki CSS

Ichki CSS — `<head>` dagi `<style>` tegi. Uning ichidagi qoidalar shu sahifadagi hamma mos elementlarga ta'sir qiladi:

```html
<!DOCTYPE html>
<html>
<head>
  <style>
    body { background-color: powderblue; }
    h1   { color: blue; }
    p    { color: red; }
  </style>
</head>
<body>
  <h1>Sarlavha</h1>
  <p>Birinchi paragraf.</p>
  <p>Ikkinchi paragraf ham qizil — alohida style yozmadik.</p>
</body>
</html>
```

Bu yerda:

* `body { background-color: powderblue; }` — butun sahifa foni;
* `h1 { color: blue; }` — hamma `<h1>` ko'k;
* `p { color: red; }` — hamma `<p>` qizil.

## Tashqi CSS

Tashqi CSS alohida faylda, masalan `styles.css`, yoziladi. HTML'da u `<link>` bilan ulanadi:

```htm
<!DOCTYPE html>
<html>
<head>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <h1>Sarlavha</h1>
  <p>Paragraf.</p>
</body>
</html>
```

`styles.css` fayli ichida HTML teglari bo'lmaydi, faqat CSS qoidalari:

```css
body {
  background-color: powderblue;
}
h1 {
  color: blue;
}
p {
  color: red;
}
```

* `rel="stylesheet"` — ulanayotgan fayl uslublar jadvali ekanini bildiradi;
* `href` — fayl manzili. U shu papkada (`styles.css`), boshqa papkada (`css/styles.css`) yoki boshqa saytda (`https://.../styles.css`) bo'lishi mumkin.

## Ko'p ishlatiladigan xususiyatlar

| Xususiyat | Nima qiladi | Misol |
|---|---|---|
| `color` | Matn rangi | `color: navy;` |
| `font-family` | Shrift | `font-family: Arial;` |
| `font-size` | Matn o'lchami | `font-size: 20px;` |
| `border` | Chegara: qalinlik, turi, rangi | `border: 2px solid gray;` |
| `padding` | Ichki bo'shliq: matn va chegara orasi | `padding: 20px;` |
| `margin` | Tashqi bo'shliq: chegaradan tashqarida | `margin: 30px;` |

```html
<style>
  h1 {
    color: navy;
    font-family: Verdana;
    font-size: 36px;
  }
  p {
    border: 2px solid gray;
    padding: 20px;
    margin: 30px;
  }
</style>
<h1>Sarlavha</h1>
<p>Bu paragrafning chegarasi bor. Chegara va matn orasida 20px ichki bo'shliq (padding), chegara tashqarisida 30px tashqi bo'shliq (margin).</p>
```

### Qaysi uslub ustun turadi

Quyidagi misolda `<style>` hamma paragraflarni yashil qiladi, lekin ikkinchi paragrafning `style` atributi kuchliroq:

```html
<style>
  p { color: green; }
</style>
<p>Bu paragraf yashil.</p>
<p style="color: purple;">Bu paragraf binafsha — inline uslub ustun.</p>
```

## Nima qilish kerak

1. `mening-saytim` papkasida `styles.css` faylini yarating.
2. `index.html` ning `<head>` qismiga `<link rel="stylesheet" href="styles.css">` qo'shing.
3. `styles.css` ga `body`, `h1`, `p` uchun qoidalar yozing: fon rangi, matn rangi, shrift.
4. Avval `style` atributida yozgan uslublaringizni CSS faylga ko'chiring va atributlarni o'chiring.
5. Brauzerda sahifani yangilang (**F5**): uslublar fayldan olinganini tekshiring.

## O'zingizni tekshiring

```quiz
? CSS nima uchun kerak?
- Sahifaga mazmun qo'shish uchun
+ Sahifaning ko'rinishini belgilash uchun
- Ma'lumotlar bazasi bilan ishlash uchun
- Rasmlarni saqlash uchun

? Tashqi CSS fayl qaysi teg bilan ulanadi?
- `<style>`
- `<css>`
+ `<link>`
- `<script>`

? Ichki CSS qayerda yoziladi?
+ `<head>` ichidagi `<style>` tegida
- `<body>` ichidagi `<p>` da
- `style` atributida
- `<title>` ichida

? `p { color: red; }` qoidasida `p` nima?
+ Selektor — qaysi elementlarga qo'llanishi
- Xususiyat
- Qiymat
- Atribut

? Paragraf qaysi rangda ko'rinadi?
| <style>
|   p { color: green; }
| </style>
| <p style="color: purple;">Matn</p>
- Yashil
+ Binafsha
- Qora
- Ikki rangda
> Inline uslub (`style` atributi) `<style>` tegidagi qoidadan ustun turadi.

? Matn va chegara orasidagi ichki bo'shliq qaysi xususiyat?
- `margin`
+ `padding`
- `border`
- `spacing`
```

## Topshiriqlar

### 1. Ichki CSS · Oson

`<style>` tegi bilan hamma `<h2>` sarlavhalarni yashil (`green`), hamma paragraflarni kulrang (`gray`) qiling. Ikkita `h2` va ikkita `p` yozing.

```solution html
<style>
  h2 { color: green; }
  p  { color: gray; }
</style>
<h2>Bahor</h2>
<p>Bahorda daraxtlar gullaydi.</p>
<h2>Yoz</h2>
<p>Yozda havo issiq bo'ladi.</p>
```

### 2. Inline'dan ichkiga · Oson

Quyidagi kodda har bir paragrafga bir xil `style` yozilgan. Ularni bitta `<style>` qoidasiga ko'chiring va atributlarni o'chiring.

```html
<p style="color: navy; font-size: 18px;">Birinchi.</p>
<p style="color: navy; font-size: 18px;">Ikkinchi.</p>
<p style="color: navy; font-size: 18px;">Uchinchi.</p>
```

```solution html
<style>
  p { color: navy; font-size: 18px; }
</style>
<p>Birinchi.</p>
<p>Ikkinchi.</p>
<p>Uchinchi.</p>
```

### 3. Ramkali paragraf · O'rtacha

Paragraflarga uslub bering: chegara 3px qattiq chiziq, rangi `tomato`; ichki bo'shliq 15px; tashqi bo'shliq 20px; shrift `Verdana`. Ikkita paragraf yozing.

```solution html
<style>
  p {
    border: 3px solid tomato;
    padding: 15px;
    margin: 20px;
    font-family: Verdana;
  }
</style>
<p>Birinchi ramkali paragraf.</p>
<p>Ikkinchi ramkali paragraf.</p>
```

### 4. Ustunlik · O'rtacha

`<style>` da hamma paragraflarni ko'k qiling. Uchta paragraf yozing; ulardan faqat o'rtadagisi inline uslub bilan qizil bo'lsin. Har bir paragraf matnida u qaysi rangda ekani va nima uchun yozilsin.

```solution html
<style>
  p { color: blue; }
</style>
<p>Ko'k — style tegidan.</p>
<p style="color: red;">Qizil — inline uslub ustun turadi.</p>
<p>Ko'k — style tegidan.</p>
```

### 5. Kichik sayt uslubi · Qiyin

To'liq HTML hujjat yozing, uslublar faqat `<head>` dagi `<style>` da bo'lsin:

* `body`: fon `#f0f4f8`, shrift `Arial`;
* `h1`: rang `#1e3a8a`, o'lcham 32px;
* `h2`: rang `#2563eb`;
* `p`: oq fon, chegara 1px `#cbd5e1`, padding 12px, margin 10px;
* sahifada `h1`, ikkita `h2` va har birining ostida paragraf.

```solution html
<!DOCTYPE html>
<html lang="uz">
<head>
  <title>Bizning sinf</title>
  <style>
    body { background-color: #f0f4f8; font-family: Arial; }
    h1 { color: #1e3a8a; font-size: 32px; }
    h2 { color: #2563eb; }
    p {
      background-color: white;
      border: 1px solid #cbd5e1;
      padding: 12px;
      margin: 10px;
    }
  </style>
</head>
<body>
  <h1>7-A sinf</h1>
  <h2>Yangiliklar</h2>
  <p>Ertaga matematika olimpiadasi bo'ladi.</p>
  <h2>To'garaklar</h2>
  <p>Dasturlash to'garagi har seshanba soat 15:00 da.</p>
</body>
</html>
```
