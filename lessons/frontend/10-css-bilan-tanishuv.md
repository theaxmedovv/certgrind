---
title: CSS bilan tanishuv
part: css-asoslari
summary: CSS qoidasi tuzilishi, CSS ulashning uch usuli, asosiy xususiyatlar, kaskad va meros, izohlar, DevTools'da CSS
minutes: 25
---

HTML bilan sahifaning mazmunini yaratdik — lekin u oq fonda qora matn, xuddi 1995-yildagidek ko'rinadi. Endi sahifaga «kiyim» kiydiramiz. **CSS** (*Cascading Style Sheets* — kaskadli uslublar jadvali) rang, shrift, o'lcham, joylashuv va animatsiyani boshqaradi. Bir xil HTML'ni CSS bilan butunlay boshqacha ko'rinishga keltirish mumkin.

## Qoidalar

1. CSS qoidasi: `selektor { xususiyat: qiymat; }`. Har bir xususiyat-qiymat jufti nuqtali vergul `;` bilan tugaydi.
2. CSS'ni ulashning uch usuli bor: `style` atributi, `<style>` tegi va tashqi `.css` fayl. Asosiy usul — **tashqi fayl**: bitta fayl butun saytni bezaydi.
3. Xususiyatlar inglizcha, kichik harflarda, so'zlar defis bilan yoziladi: `background-color`, `font-size`.
4. O'lchamda son va birlik birga yoziladi: `20px` (`20 px` emas). Faqat `0` ga birlik shart emas.
5. Izoh `/* … */` ichida yoziladi — brauzer uni o'qimaydi.
6. Bir elementga bir xil kuchdagi ikki qoida tegsa, **keyinroq** yozilgani g'olib bo'ladi (kaskad).
7. Ba'zi xususiyatlar (`color`, `font-family`, `font-size`) ota elementdan bolalariga **meros** o'tadi, boshqalari (`border`, `background`, `padding`) o'tmaydi.
8. Brauzer xato yozilgan xususiyatni jimgina tashlab ketadi. Natija o'zgarmasa — imloni, `:` va `;` ni tekshiring.

## Birinchi CSS

```html
<style>
  body {
    background-color: lightyellow;
  }
  h1 {
    color: darkblue;
    text-align: center;
  }
  p {
    color: #444;
    font-size: 20px;
  }
</style>

<h1>Salom, CSS!</h1>
<p>Bu matn kulrang va kattaroq.</p>
```

`darkblue` ni `crimson` ga, `20px` ni `28px` ga o'zgartirib ko'ring.

## CSS qoidasining tuzilishi

```css
h1 {
  color: darkblue;
  text-align: center;
}
```

| Qism | Nomi | Vazifasi |
|---|---|---|
| `h1` | selektor | **qaysi** elementlarni bezash: barcha `<h1>` lar |
| `{ … }` | bloklar qavsi | qoida ichidagi barcha deklaratsiyalar |
| `color` | xususiyat | **nimani** o'zgartirish: matn rangini |
| `darkblue` | qiymat | **qanday** qilib: to'q ko'k |
| `color: darkblue;` | deklaratsiya | bitta «xususiyat: qiymat;» jufti |

## CSS'ni ulashning uch usuli

**1. `style` atributi (inline)** — faqat shu bitta elementga ta'sir qiladi:

```html
<p style="color: green; font-size: 22px;">Yashil va katta matn</p>
<p>Oddiy matn</p>
```

Bu usul tez, lekin noqulay: har bir elementga alohida yozish kerak va HTML bilan CSS aralashib ketadi.

**2. `<style>` tegi** — `<head>` ichida, butun sahifaga ta'sir qiladi. Bu darslardagi misollarda shu usuldan foydalanamiz:

```htm
<head>
  <style>
    p { color: green; }
  </style>
</head>
```

**3. Tashqi fayl** — eng to'g'ri usul. CSS alohida `style.css` faylida turadi, HTML esa uni `<link>` bilan ulaydi:

```text
mening-saytim/
├── index.html
├── aloqa.html
└── style.css
```

```htm
<!-- index.html va aloqa.html ning <head> qismida -->
<link rel="stylesheet" href="style.css">
```

```css
/* style.css */
body {
  background-color: #f5f5ff;
}
h1 {
  color: rebeccapurple;
}
```

Endi `style.css` dagi bitta o'zgarish saytning **barcha** sahifalarini o'zgartiradi.

!!! info "Misollar haqida"
    Bu sahifadagi misollarda qisqalik uchun `<style>` to'g'ridan-to'g'ri kod boshida yozilgan, `<head>` va `<body>` tushirib qoldirilgan — brauzer ularni o'zi qo'shadi. O'z loyihangizda esa doim to'liq skelet va tashqi `style.css` faylidan foydalaning.

## Eng ko'p ishlatiladigan xususiyatlar

| Xususiyat | Nima qiladi | Misol |
|---|---|---|
| `color` | Matn rangi | `color: red;` |
| `background-color` | Fon rangi | `background-color: #eef;` |
| `font-size` | Shrift o'lchami | `font-size: 18px;` |
| `font-family` | Shrift turi | `font-family: Arial, sans-serif;` |
| `text-align` | Matnni tekislash | `text-align: center;` |
| `border` | Chegara chizig'i | `border: 2px solid black;` |
| `padding` | Ichki bo'sh joy | `padding: 10px;` |
| `margin` | Tashqi bo'sh joy | `margin: 20px;` |
| `width` | Kenglik | `width: 300px;` |

Har biri haqida keyingi darslarda batafsil gaplashamiz. Hozir ularni birga ishlatib ko'raylik:

```html
<style>
  body {
    font-family: Arial, sans-serif;
    background-color: #eef2ff;
  }
  h1 {
    color: white;
    background-color: #4f46e5;
    text-align: center;
    padding: 12px;
  }
  p {
    border: 2px solid #4f46e5;
    padding: 10px;
    width: 260px;
  }
</style>

<h1>Bilimdon</h1>
<p>Chegarasi va ichki bo'sh joyi bor paragraf.</p>
```

## Kaskad: kim g'olib?

«Cascading» — «sharshara» degani: qoidalar yuqoridan pastga qarab oqadi va bir xil element uchun keyingi qoida oldingisini **ustidan yozadi**:

```html
<style>
  p { color: blue; }
  p { color: green; }
</style>
<p>Men qaysi rangdaman?</p>
```

Paragraf yashil — chunki `green` keyin yozilgan. Qoidalar o'rnini almashtiring va natijani ko'ring. Inline `style` atributi esa `<style>` dagi qoidalardan kuchliroq:

```html
<style>
  p { color: green; }
</style>
<p>Yashil</p>
<p style="color: crimson;">Inline uslub g'olib — qizil</p>
```

Qoidalarning «kuchi» (selektorlar aniqligi) haqida keyingi darsda batafsil gaplashamiz.

## Meros

Ba'zi xususiyatlar ota elementdan bolalarga o'tadi. `body` ga `color` bersangiz, sahifadagi deyarli barcha matn shu rangda bo'ladi — har bir tegga alohida yozish shart emas:

```html
<style>
  body {
    color: darkgreen;
    font-family: Georgia, serif;
    border: 3px dashed orange;
  }
</style>
<h2>Sarlavha ham to'q yashil</h2>
<p>Paragraf ham — <strong>qalin so'z</strong> ham.</p>
<p>Lekin chegara (border) faqat body'ning o'zida — u meros o'tmaydi.</p>
```

## Xatolar va izohlar

CSS'da xato bo'lsa, brauzer xato haqida xabar bermaydi — shunchaki o'sha qatorni bajarmaydi. Quyidagi kodda uchta xato bor, shuning uchun paragraf bezalmay qoldi:

```html
<!-- Bu kodda xato bor: CSS ishlamayapti -->
<style>
  /* Paragraf: qizil, katta, sariq fonda */
  p {
    colr: red;
    font-size: 24 px;
    background-color yellow;
  }
</style>
<p>Nega men bezalmadim?</p>
```

Xatolar: `colr` → `color`, `24 px` → `24px`, `background-color` dan keyin `:` yo'q. Ularni tuzating.

!!! tip "DevTools — CSS uchun eng yaxshi yordamchi"
    `F12` → **Elements** da elementni tanlang, o'ngdagi **Styles** bo'limida unga qaysi CSS qoidalari ta'sir qilayotganini ko'rasiz. Xato xususiyatlar ustidan chizilgan va sariq belgi bilan ko'rinadi. Qiymatlarni shu yerning o'zida o'zgartirib, natijani darhol ko'rish mumkin (sahifa yangilansa, o'zgarishlar yo'qoladi).

## Nima qilish kerak

1. `mening-saytim` papkasida `style.css` faylini yarating.
2. `index.html` ning `<head>` qismiga `<link rel="stylesheet" href="style.css">` qo'shing.
3. `style.css` ga `body` uchun fon rangi va shrift (`font-family: Arial, sans-serif;`) yozing.
4. `h1` ga rang va `text-align: center;`, `p` ga `font-size` bering. Har bir qoida ustiga izoh yozing.
5. Saqlang va sahifani yangilang. O'zgarmagan bo'lsa — `<link>` dagi fayl nomini va qoidalardagi `:` va `;` ni tekshiring.
6. `F12` → **Elements** → **Styles** da `h1` rangini o'zgartirib ko'ring; yoqqan rangni `style.css` ga ko'chiring.
7. `aloqa.html` ga ham xuddi shu `<link>` ni qo'shing — ikkala sahifa bir xil uslubda bo'lishiga ishonch hosil qiling.

## O'zingizni tekshiring

```quiz
? CSS qoidasining to'g'ri yozilishi qaysi?
- `h1 = color: red`
- `h1 (color: red;)`
+ `h1 { color: red; }`
- `<h1 color="red">`

? `p { font-size: 18px; }` da `font-size` nima?
- Selektor
+ Xususiyat
- Qiymat
- Birlik

? Butun saytga bitta CSS faylini ulashning to'g'ri usuli qaysi?
- `<style src="style.css">`
+ `<link rel="stylesheet" href="style.css">`
- `<css href="style.css">`
- `<script src="style.css">`
> Tashqi CSS fayl `<head>` ichida `<link>` tegi bilan ulanadi.

? Paragraf qaysi rangda bo'ladi?
| <style>
|   p { color: red; }
|   p { color: blue; }
| </style>
| <p>Matn</p>
- Qizil
+ Ko'k
- Binafsha (aralashadi)
- Qora
> Kuchi bir xil qoidalardan keyinroq yozilgani g'olib.

? Qaysi xususiyat ota elementdan bolalariga meros o'tadi?
+ `color`
- `border`
- `background-color`
- `padding`

? Nega bu qoida ishlamaydi?
| p { font-size: 20 px; }
- `p` selektori noto'g'ri
+ Son va birlik orasida probel bor
- `font-size` degan xususiyat yo'q
- Oxirida `;` bo'lmasligi kerak
> To'g'risi: `20px`.
```

## Topshiriqlar

### 1. Ranglar · Oson

Sahifa foni och ko'k (`lightblue`), sarlavha to'q ko'k (`navy`) va markazda, paragraf matni 18 piksel bo'lsin.

```html
<style>
  /* shu yerga yozing */
</style>
<h1>Mening sahifam</h1>
<p>CSS bilan bezalgan birinchi sahifam.</p>
```

```solution html
<style>
  body {
    background-color: lightblue;
  }
  h1 {
    color: navy;
    text-align: center;
  }
  p {
    font-size: 18px;
  }
</style>
<h1>Mening sahifam</h1>
<p>CSS bilan bezalgan birinchi sahifam.</p>
```

### 2. Inline'dan style'ga · Oson

Quyidagi kodda bir xil uslub har bir paragrafga alohida yozilgan. Uni bitta `<style>` qoidasiga ko'chiring va `style` atributlarini olib tashlang — natija o'zgarmasin.

```html
<p style="color: purple; font-size: 20px;">Birinchi</p>
<p style="color: purple; font-size: 20px;">Ikkinchi</p>
<p style="color: purple; font-size: 20px;">Uchinchi</p>
```

```solution html
<style>
  p {
    color: purple;
    font-size: 20px;
  }
</style>
<p>Birinchi</p>
<p>Ikkinchi</p>
<p>Uchinchi</p>
```

### 3. CSS tuzatuvchi · O'rtacha

Bu kodda to'rtta xato bor, shuning uchun sahifa bezalmayapti. Hammasini toping va tuzating.

```html
<!-- Bu kodda xato bor: to'rtta xatoni toping -->
<style>
  body {
    background-colour: #fff7ed;
  }
  h1 {
    color: #c2410c
    text-align: centre;
  }
  p {
    font-size: 19 px;
  }
</style>
<h1>Kuzgi bog'</h1>
<p>Barglar sarg'aydi va to'kila boshladi.</p>
```

```solution html
<style>
  body {
    background-color: #fff7ed;   /* colour emas — color */
  }
  h1 {
    color: #c2410c;              /* oxiriga ; qo'yildi */
    text-align: center;          /* centre emas — center */
  }
  p {
    font-size: 19px;             /* son va birlik orasida probel yo'q */
  }
</style>
<h1>Kuzgi bog'</h1>
<p>Barglar sarg'aydi va to'kila boshladi.</p>
```

### 4. Tabriknoma · O'rtacha

Do'stingizga tug'ilgan kun tabriknomasi: `body` uchun fon rangi va shrift (meros orqali hamma matnga o'tadi), sarlavha markazda va rangli fonda (`background-color`, `color`, `padding`), tabrik matni chegarali (`border`) va ichki bo'sh joyli paragrafda. Har bir qoida ustiga izoh yozing.

```solution html
<style>
  /* butun sahifa: fon va shrift (shrift barcha matnga meros o'tadi) */
  body {
    background-color: #fdf2f8;
    font-family: Verdana, sans-serif;
  }
  /* sarlavha: markazda, pushti fonda oq matn */
  h1 {
    text-align: center;
    color: white;
    background-color: #db2777;
    padding: 14px;
  }
  /* tabrik matni: chegarali quti */
  p {
    border: 3px dotted #db2777;
    padding: 12px;
    font-size: 18px;
  }
</style>
<h1>Tug'ilgan kuning muborak, Jasur! 🎂</h1>
<p>Senga sog'lik, omad va ko'plab yangi kashfiyotlar tilayman. Hamisha shunday quvnoq bo'l!</p>
```

### 5. Semantik sahifani bezash · Qiyin

Quyidagi HTML'ni o'zgartirmasdan, faqat `<style>` orqali bezang:

* `body`: fon rangi, `Arial, sans-serif` shrifti va asosiy matn rangi (meros);
* `header`: to'q fon va oq matn — `<h1>` ham oq bo'lishi kerak; menyudagi havolalar meros olmaydi, ularni alohida oq qiling;
* `main` ning paragraflari 18 piksel;
* `aside`: chegarali va boshqa fon rangida;
* `footer`: matn markazda va kulrang;
* kaskadni ishlating: avval barcha `h2` larga bitta rang bering, keyin pastroqda `aside h2` uchun boshqa rang yozing;
* har bir qism uchun izoh yozing.

Yordam: `nav a` selektori «`nav` ichidagi barcha `a` lar» degani, `main p` — «`main` ichidagi paragraflar». Bunday selektorlarni keyingi darsda batafsil o'rganamiz.

```html
<header>
  <h1>Kitobxon</h1>
  <nav><a href="index.html">Bosh sahifa</a> | <a href="aloqa.html">Aloqa</a></nav>
</header>
<main>
  <h2>Oyning kitobi</h2>
  <p>«Sariq devni minib» — Hashamning sarguzashtlari haqida.</p>
</main>
<aside>
  <h2>Bilasizmi?</h2>
  <p>Kitob o'qish xotirani mustahkamlaydi.</p>
</aside>
<footer>&copy; 2026 Kitobxon</footer>
```

```solution html
<style>
  /* butun sahifa */
  body {
    background-color: #f8fafc;
    font-family: Arial, sans-serif;
    color: #1e293b;
  }
  /* shapka: to'q fon, oq matn (h1 rangni meros oladi) */
  header {
    background-color: #1e3a8a;
    color: white;
    padding: 10px;
  }
  /* havolalar rangni meros olmaydi — alohida beramiz */
  nav a {
    color: white;
  }
  /* asosiy matn */
  main p {
    font-size: 18px;
  }
  /* barcha bo'lim sarlavhalari */
  h2 {
    color: #1e3a8a;
  }
  /* yon blok: kaskad bo'yicha pastroqdagi qoida g'olib */
  aside {
    background-color: #fef9c3;
    border: 2px solid #eab308;
    padding: 10px;
  }
  aside h2 {
    color: #a16207;
  }
  /* pastki qism */
  footer {
    text-align: center;
    color: gray;
  }
</style>
<header>
  <h1>Kitobxon</h1>
  <nav><a href="index.html">Bosh sahifa</a> | <a href="aloqa.html">Aloqa</a></nav>
</header>
<main>
  <h2>Oyning kitobi</h2>
  <p>«Sariq devni minib» — Hashamning sarguzashtlari haqida.</p>
</main>
<aside>
  <h2>Bilasizmi?</h2>
  <p>Kitob o'qish xotirani mustahkamlaydi.</p>
</aside>
<footer>&copy; 2026 Kitobxon</footer>
```
