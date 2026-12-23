---
title: CSS bilan tanishuv
part: asoslar
summary: CSS nima va nima uchun kerak; qoida tuzilishi — selektor, xususiyat, qiymat; CSS qo'shishning uch usuli; bir nechta uslub manbai va kaskad tartibi; izohlar; CSS xatolari va brauzer ularni qanday o'tkazib yuboradi
minutes: 25
w3s: css_intro css_syntax css_howto css_howto_internal css_howto_inline css_howto_multiple_cascade css_comments css_errors
---

CSS (Cascading Style Sheets — «pog'onali uslublar jadvali») HTML elementlari ekranda qanday ko'rinishini belgilaydi: rang, shrift, o'lcham, bo'shliq, joylashuv. Bitta CSS faylni o'zgartirib, butun saytning ko'rinishini o'zgartirish mumkin.

## Qoidalar

1. CSS qoidasi ikki qismdan iborat: **selektor** (qaysi elementlarga) va **e'lonlar bloki** `{ ... }` (nimani o'zgartirish).
2. Har bir e'lon: `xususiyat: qiymat;`. E'lonlar nuqtali vergul bilan tugaydi.
3. CSS uch usulda qo'shiladi: tashqi fayl (`<link>`), ichki (`<style>`), inline (`style` atributi).
4. Bir element uchun bir nechta qoida to'qnashsa: inline uslub ustun; keyin ichki va tashqi uslublar — qaysi biri **keyinroq** yozilgan bo'lsa; eng oxirida brauzerning odatiy uslubi.
5. Izoh `/*` bilan boshlanib `*/` bilan tugaydi va bir necha qatorli bo'lishi mumkin.
6. Brauzer tushunmagan e'lonni o'tkazib yuboradi va qolganlarini bajaradi. Shuning uchun CSS xatosi sahifani buzmaydi, lekin uslub ishlamay qoladi.

## CSS qoidasining tuzilishi

```css
h1 {
  color: blue;
  font-size: 12px;
}
```

```text
h1        { color : blue ;  font-size : 12px ; }
│           │       │       │           │
│           │       │       │           └─ qiymat
│           │       │       └─ xususiyat
│           │       └─ qiymat
│           └─ xususiyat
└─ selektor
```

* **selektor** — qaysi HTML elementlariga qo'llanishi (`h1`, `p`, `.karta`);
* **xususiyat** — nimani o'zgartirish (`color`, `font-size`);
* **qiymat** — qanday qilib (`blue`, `12px`).

```html
<style>
  p {
    color: red;
    text-align: center;
  }
</style>
<p>Bu paragraf qizil va markazda.</p>
<p>Bu ham — bitta qoida hamma paragraflarga ishladi.</p>
```

## CSS qo'shishning uch usuli

### Tashqi CSS

Uslublar alohida `.css` faylda. HTML'da `<head>` ichida ulanadi:

```htm
<head>
  <link rel="stylesheet" href="css/style.css">
</head>
```

`style.css` ichida faqat CSS bo'ladi, HTML teglari yo'q:

```css
body {
  background-color: lightblue;
}
h1 {
  color: navy;
  margin-left: 20px;
}
```

Saytning hamma sahifalari bitta faylni ulaydi — bitta joyda o'zgartirish butun saytga ta'sir qiladi. Katta saytlar uchun eng to'g'ri usul shu.

### Ichki CSS

Faqat shu sahifa uchun uslublar `<head>` dagi `<style>` tegida:

```html
<!DOCTYPE html>
<html>
<head>
  <style>
    body { background-color: linen; }
    h1 { color: maroon; margin-left: 40px; }
  </style>
</head>
<body>
  <h1>Ichki CSS</h1>
  <p>Uslublar shu sahifaning style tegida.</p>
</body>
</html>
```

### Inline CSS

Bitta element uchun `style` atributi:

```html
<h1 style="color: blue; text-align: center;">Inline uslubli sarlavha</h1>
<p style="color: red;">Inline uslubli paragraf.</p>
```

Inline uslub kodni chalkashtiradi: HTML va ko'rinish aralashib ketadi. Uni kamdan-kam, tezkor sinov uchun ishlating.

## Kaskad: qaysi uslub ustun turadi

Bitta elementga bir nechta joydan uslub kelishi mumkin. Brauzer ularni shu tartibda qo'llaydi (pastdagisi ustun):

1. brauzerning odatiy uslubi;
2. tashqi va ichki CSS — kodda qaysi biri **keyinroq** kelsa, o'sha ustun;
3. inline uslub (`style` atributi).

```html
<style>
  h2 { color: navy; }
  h2 { color: orange; }
</style>
<h2>Bu sarlavha to'q sariq: ikkinchi qoida keyin yozilgan</h2>
<h2 style="color: green;">Bu yashil: inline uslub hammasidan ustun</h2>
```

Agar `<link>` `<style>` dan keyin yozilsa, tashqi fayl ustun bo'ladi:

```htm
<head>
  <style> h1 { color: orange; } </style>
  <link rel="stylesheet" href="style.css">   <!-- style.css dagi h1 rangi ustun -->
</head>
```

To'qnashmaydigan xususiyatlar esa qo'shilib ketadi: bir qoida rangni, ikkinchisi shriftni bersa, element ikkalasini ham oladi. Bu «kaskad» (pog'ona) degani.

Kaskadning to'liq qoidalari (selektor aniqligi, `!important`) 29-darsda.

## Izohlar

```html
<style>
  /* Bu bir qatorli izoh */
  p {
    color: red; /* qator oxiridagi izoh */
    /* font-size: 30px;  — vaqtincha o'chirilgan */
  }
  /*
    Bu bir necha qatorli izoh.
    Brauzer uni o'qimaydi.
  */
</style>
<p>Paragraf qizil, lekin katta emas: font-size izohga olingan.</p>
```

CSS'da `//` izoh emas — u xatoga olib keladi. HTML izohi `<!-- -->` esa faqat HTML qismida ishlaydi.

## CSS xatolari

Brauzer CSS xatosini ko'rsatmaydi — u tushunmagan qismni jimgina o'tkazib yuboradi. Uchta ko'p uchraydigan xato:

```html
<!-- Bu kodda xato bor: CSS qoidalaridagi xatolarni toping -->
<style>
  .birinchi { colr: red; font-size: 20px; }
  .ikkinchi { color: blue font-size: 20px; }
  .uchinchi { color: green;
  .tortinchi { color: purple; }
</style>
<p class="birinchi">1. «colr» — noto'g'ri xususiyat: rang ishlamadi, o'lcham ishladi.</p>
<p class="ikkinchi">2. Nuqtali vergul yo'q: ikkala e'lon ham ishlamadi.</p>
<p class="uchinchi">3. Yopuvchi qavs yo'q: bu qoida ishladi, lekin keyingisi uning ichida qolib ketdi.</p>
<p class="tortinchi">4. Bu qoida ham ishlamadi.</p>
```

* **1-xato:** `colr` — brauzer bu xususiyatni bilmaydi, faqat shu e'lonni tashlab ketadi;
* **2-xato:** `blue` dan keyin `;` yo'q — brauzer `blue font-size: 20px` ni bitta noto'g'ri qiymat deb o'qiydi va ikkalasini ham tashlab ketadi;
* **3-xato:** `}` yopilmagan — brauzer keyingi qoidani ham shu blok ichida deb o'qiydi, shuning uchun `.tortinchi` ishlamaydi.

Xatoni topish: **F12** → Elements → elementni tanlang → **Styles** panelida noto'g'ri e'lonlar ustidan chizilgan va sariq ogohlantirish belgisi bilan ko'rinadi.

## Nima qilish kerak

1. Saytingiz papkasida `css/style.css` faylini yarating va uni hamma sahifalarga `<link>` bilan ulang.
2. `body`, `h1`, `p` uchun uslublar yozing: fon rangi, matn rangi, shrift.
3. Sahifalardagi `style` atributlarini va `<style>` teglarini `style.css` ga ko'chiring.
4. Fayl boshiga izoh yozing: sayt nomi, muallif, sana. Har bir qoidalar guruhidan oldin ham izoh yozing.
5. Atayin bitta xato qiling (masalan, `;` ni o'chiring) va **F12** → Styles panelida uni toping.

## O'zingizni tekshiring

```quiz
? `p { color: red; }` qoidasida selektor qaysi?
+ `p`
- `color`
- `red`
- `{ }`

? CSS e'lonlari nima bilan ajratiladi?
- Vergul bilan
+ Nuqtali vergul bilan
- Nuqta bilan
- Probel bilan

? Butun sayt uchun eng to'g'ri usul qaysi?
+ Tashqi CSS fayl
- Har bir elementda `style` atributi
- Har bir sahifada `<style>`
- `<font>` tegi

? Sarlavha qaysi rangda?
| <style>
|   h2 { color: navy; }
|   h2 { color: orange; }
| </style>
| <h2>Sarlavha</h2>
- To'q ko'k
+ To'q sariq
- Qora
- Ikkala rangda
> Bir xil aniqlikdagi ikki qoidadan keyin yozilgani ustun turadi.

? CSS izohi qanday yoziladi?
- `// izoh`
- `<!-- izoh -->`
+ `/* izoh */`
- `# izoh`

? `color: blue font-size: 20px;` (orada `;` yo'q) yozilsa nima bo'ladi?
- Ikkalasi ham ishlaydi
- Faqat rang ishlaydi
+ Ikkala e'lon ham ishlamaydi
- Butun sahifa ochilmaydi
```

## Topshiriqlar

### 1. Birinchi qoida · Oson

`<style>` bilan hamma `h1` larni yashil va markazga tekislangan, hamma paragraflarni kulrang (`#555`) qiling. Bitta `h1` va ikkita `p` yozing.

```solution html
<style>
  h1 { color: green; text-align: center; }
  p { color: #555; }
</style>
<h1>Bog'imiz</h1>
<p>Bog'imizda olma va o'rik daraxtlari bor.</p>
<p>Bahorda hammasi gullaydi.</p>
```

### 2. Izohlar · Oson

Quyidagi CSS'ga izohlar qo'shing: boshida «Asosiy uslublar», har bir qoida oldida nima qilishi. `font-size` qatorini o'chirmasdan izohga oling.

```html
<style>
  body { background-color: #f8fafc; }
  h1 { color: navy; font-size: 40px; }
</style>
<h1>Sarlavha</h1>
```

```solution html
<style>
  /* Asosiy uslublar */

  /* Sahifa foni */
  body { background-color: #f8fafc; }

  /* Sarlavha rangi */
  h1 {
    color: navy;
    /* font-size: 40px; */
  }
</style>
<h1>Sarlavha</h1>
```

### 3. Xatolarni tuzating · O'rtacha

Quyidagi CSS'da to'rtta xato bor: noto'g'ri xususiyat nomi, tushib qolgan nuqtali vergul, `//` izoh va yopilmagan qavs. Tuzating.

```html
<!-- Bu kodda xato bor: uni tuzating -->
<style>
  h1 { colour: red; }
  p { color: blue font-size: 18px; }
  // tugmalar
  .tugma { background-color: green;
  .karta { border: 1px solid gray; }
</style>
<h1>Sarlavha</h1>
<p>Paragraf</p>
<button class="tugma">Tugma</button>
<div class="karta">Karta</div>
```

```solution html
<style>
  h1 { color: red; }
  p { color: blue; font-size: 18px; }
  /* tugmalar */
  .tugma { background-color: green; }
  .karta { border: 1px solid gray; }
</style>
<h1>Sarlavha</h1>
<p>Paragraf</p>
<button class="tugma">Tugma</button>
<div class="karta">Karta</div>
```

### 4. Kaskadni tekshirish · O'rtacha

Uchta paragraf yozing. `<style>` da avval hamma paragraflarni ko'k, keyin (pastroqda) qizil qiling. Uchinchi paragrafga inline uslub bilan yashil rang bering. Har bir paragraf matnida u qaysi rangda ekani va nima uchun yozilsin.

```solution html
<style>
  p { color: blue; }
  p { color: red; }
</style>
<p>Qizil — ikkinchi qoida keyin yozilgan.</p>
<p>Qizil — xuddi shu sabab.</p>
<p style="color: green;">Yashil — inline uslub ustun.</p>
```

### 5. Uslublarni birlashtirish · Qiyin

Quyidagi sahifada uslublar uch joyga tarqalgan. Hammasini bitta `<style>` ga to'plang, natija o'zgarmasin. Qoidalarni guruhlab, izohlar bilan yozing.

```html
<!DOCTYPE html>
<html>
<head>
  <style>
    h1 { color: navy; }
  </style>
</head>
<body style="background-color: #fefce8;">
  <h1 style="text-align: center;">Kundalik</h1>
  <p style="color: #374151; font-size: 18px;">Bugun CSS'ni o'rgandim.</p>
  <p style="color: #374151; font-size: 18px;">Ertaga davom etaman.</p>
</body>
</html>
```

```solution html
<!DOCTYPE html>
<html>
<head>
  <style>
    /* Sahifa */
    body { background-color: #fefce8; }

    /* Sarlavha */
    h1 {
      color: navy;
      text-align: center;
    }

    /* Matn */
    p {
      color: #374151;
      font-size: 18px;
    }
  </style>
</head>
<body>
  <h1>Kundalik</h1>
  <p>Bugun CSS'ni o'rgandim.</p>
  <p>Ertaga davom etaman.</p>
</body>
</html>
```
