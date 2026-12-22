---
title: HTML hujjat tuzilishi
part: html-asoslari
summary: DOCTYPE, html, head va body, meta teglar, sahifa sarlavhasi, ichma-ich joylashish va chekinish, Emmet
minutes: 20
---

Birinchi darsda bir necha teg yozib, brauzerda natija ko'rdik. Lekin haqiqiy veb sahifa faylida bu teglar maxsus **skelet** ichida turadi. Skelet brauzerga sahifa qaysi tilda, qaysi kodlashda yozilganini, yorliqda (tab) qanday nom ko'rinishini va ekranda nima chiqishini aytadi.

## Qoidalar

1. Har bir HTML fayl `<!DOCTYPE html>` qatori bilan boshlanadi — u brauzerga «bu zamonaviy HTML» deydi.
2. Butun sahifa `<html lang="uz">` … `</html>` ichida bo'ladi. `lang` — sahifa tili (o'zbekcha uchun `uz`).
3. `<html>` ichida ikki qism bor: `<head>` — sahifa **haqida** ma'lumot (ekranda ko'rinmaydi) va `<body>` — ekranda **ko'rinadigan** hamma narsa.
4. `<head>` ichida doim `<meta charset="UTF-8">` va `<title>` bo'lsin. UTF-8 bo'lmasa, o'zbekcha harflar va emoji buzilib chiqishi mumkin.
5. Telefonlarda sahifa to'g'ri ko'rinishi uchun `<head>` ga `viewport` meta tegi qo'shiladi.
6. Elementlar ichma-ich joylashadi, lekin **kesishmaydi**: oxirgi ochilgan teg birinchi yopiladi.
7. Ichkaridagi element ota elementga nisbatan 2 ta probel ichkariga suriladi — kod o'qishga oson bo'ladi.
8. Sahifada faqat bitta `<head>`, bitta `<title>` va bitta `<body>` bo'ladi.

## Sahifa skeleti

Quyida to'liq, to'g'ri tuzilgan HTML sahifa. Uni o'z fayllaringiz uchun namuna sifatida saqlab qo'ying:

```html
<!DOCTYPE html>
<html lang="uz">
  <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mening sahifam</title>
  </head>
  <body>
    <h1>Xush kelibsiz!</h1>
    <p>Bu sahifa to'g'ri skelet bilan yozilgan.</p>
  </body>
</html>
```

Har bir qator nima qiladi:

| Kod | Vazifasi |
|---|---|
| `<!DOCTYPE html>` | Hujjat turi: brauzer sahifani zamonaviy HTML qoidalari bo'yicha o'qiydi |
| `<html lang="uz">` | Butun sahifaning «ildiz» elementi; `lang` — sahifa tili (qidiruv tizimlari va ekran o'quvchi dasturlar uchun) |
| `<head>` | Sahifa haqidagi xizmat ma'lumotlari — ekranda ko'rinmaydi |
| `<meta charset="UTF-8">` | Harflar kodlashi: lotin, kirill, o'zbekcha belgilar va emoji to'g'ri chiqadi |
| `<meta name="viewport" ...>` | Telefonda sahifa ekran kengligiga moslanadi, kichrayib ketmaydi |
| `<title>` | Brauzer yorlig'ida (tab) va qidiruv natijalarida ko'rinadigan nom |
| `<body>` | Ekranda ko'rinadigan hamma narsa shu yerda: sarlavha, matn, rasm |

!!! info "Natija oynasida title ko'rinmaydi"
    `<title>` sahifaning o'zida emas, brauzer **yorlig'ida** ko'rinadi. Uni ko'rish uchun faylni o'z kompyuteringizda brauzerda oching.

## head: sahifa haqida ma'lumot

`<head>` ichidagi teglar foydalanuvchiga ko'rinmaydi, lekin juda muhim. Ko'p uchraydiganlari:

```htm
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="7-A sinf o'quvchisining shaxsiy sahifasi">
  <title>Aziza — shaxsiy sahifa</title>
  <link rel="stylesheet" href="style.css">
</head>
```

* `description` — Google kabi qidiruv tizimlari natijada sarlavha ostida ko'rsatadigan qisqa tavsif;
* `<link rel="stylesheet">` — CSS faylini ulaydi (buni 10-darsda batafsil o'rganamiz).

## body: ko'rinadigan qism

Ekranda ko'rinishi kerak bo'lgan hamma narsa `<body>` ichiga yoziladi. Quyidagi misolda `<body>` ichiga yana bitta paragraf qo'shib ko'ring:

```html
<!DOCTYPE html>
<html lang="uz">
  <head>
    <meta charset="UTF-8">
    <title>Ob-havo</title>
  </head>
  <body>
    <h1>Bugungi ob-havo</h1>
    <p>Toshkent: +18°C, quyoshli ☀️</p>
    <p>Samarqand: +15°C, bulutli ⛅</p>
  </body>
</html>
```

`°` va emoji to'g'ri chiqyapti — buning sababi `<meta charset="UTF-8">`.

## Ichma-ich joylashish

Elementlar bir-birining ichida joylashadi. Ichidagi element **bola** (child), uni o'rab turgani **ota** (parent) element deyiladi. Bitta otaning bolalari o'zaro **aka-uka** (sibling). Yuqoridagi sahifaning tuzilishi daraxtga o'xshaydi:

```text
html
├── head
│   ├── meta
│   └── title
└── body
    ├── h1
    ├── p
    └── p
```

Eng muhim qoida: teglar **kesishmasligi** kerak. Ichkarida ochilgan teg tashqaridagisidan oldin yopiladi:

```htm
<p>Bu <a href="https://uz.wikipedia.org">to'g'ri</a> yozilgan.</p>   ✅ a — p ning ichida
<p>Bu <a href="https://uz.wikipedia.org">noto'g'ri</p></a> yozilgan.  ❌ teglar kesishgan
```

## Chekinish va bo'sh joylar

Brauzer HTML'dagi bir nechta probel va yangi qatorlarni **bitta probel** deb hisoblaydi. Shuning uchun quyidagi ikki paragraf ekranda bir xil ko'rinadi:

```html
<p>Bu     matnda     ko'p     probel     bor.</p>
<p>
  Bu matnda
  yangi qatorlar
  bor.
</p>
```

Demak, chekinish (ichkariga surish) natijaga ta'sir qilmaydi — u **odamlar** uchun: kodni o'qish va xatoni topishni osonlashtiradi. Quyidagi ikki kod bir xil ishlaydi, lekin qaysi birini o'qish oson?

```htm
<body><h1>Sarlavha</h1><p>Matn <a href="https://kun.uz">havola</a></p></body>

<body>
  <h1>Sarlavha</h1>
  <p>Matn <a href="https://kun.uz">havola</a></p>
</body>
```

!!! tip "Emmet — tez yozish usuli"
    VS Code'da bo'sh `.html` faylda `!` belgisini yozib, `Tab` (yoki `Enter`) bosing — butun skelet o'zi paydo bo'ladi. `p` yozib `Tab` bossangiz `<p></p>`, `h1` → `<h1></h1>` hosil bo'ladi. Bu usul **Emmet** deyiladi va VS Code'da tayyor turadi.

## Nima qilish kerak

1. `mening-saytim` papkasida yangi fayl oching va uni `index.html` deb saqlang (eski fayl bo'lsa, uni tozalang).
2. Faylda `!` yozib `Tab` bosing — Emmet skelet yaratadi.
3. `lang="en"` ni `lang="uz"` ga, `<title>` ichidagi `Document` so'zini sahifangiz nomiga o'zgartiring.
4. `<body>` ichiga `<h1>` sarlavha va ikkita `<p>` paragraf yozing; har bir ichki qatorni 2 probel ichkariga suring.
5. Saqlang va sahifani brauzerda oching. Yorliqda o'z `<title>` ingizni toping.
6. `F12` → **Elements** bo'limida sahifa daraxtini oching: `head` va `body` ni yig'ib-yoyib ko'ring.
7. Kodni [validator.w3.org](https://validator.w3.org/#validate_by_input) saytiga joylab, xato yo'qligini tekshiring.

## O'zingizni tekshiring

```quiz
? HTML fayl qaysi qator bilan boshlanadi?
- `<html>`
- `<head>`
+ `<!DOCTYPE html>`
- `<meta charset="UTF-8">`

? Ekranda **ko'rinadigan** hamma narsa qaysi teg ichiga yoziladi?
- `<head>`
+ `<body>`
- `<title>`
- `<meta>`

? `<title>` dagi matn qayerda ko'rinadi?
- Sahifaning eng tepasida, katta harflar bilan
+ Brauzer yorlig'ida (tab) va qidiruv natijalarida
- Sahifaning pastida
- Hech qayerda
> `<title>` — `<head>` ning qismi, u sahifada emas, yorliqda ko'rinadi.

? O'zbekcha harflar va emoji buzilmasligi uchun qaysi teg kerak?
+ `<meta charset="UTF-8">`
- `<html lang="uz">`
- `<meta name="viewport">`
- `<!DOCTYPE html>`
> `lang` — tilni bildiradi, lekin belgilarni to'g'ri chiqarish kodlash (`charset`) ishi.

? Qaysi kodda teglar to'g'ri joylashgan?
- `<p><a href="#">havola</p></a>`
+ `<p><a href="#">havola</a></p>`
- `<a href="#"><p>havola</a></p>`
- `</p><a href="#">havola</a><p>`
> Oxirgi ochilgan teg (`<a>`) birinchi yopiladi.

? Brauzer bu paragrafni qanday ko'rsatadi?
| <p>Salom,       dunyo!</p>
- `Salom,       dunyo!` (probellar saqlanadi)
+ `Salom, dunyo!`
- Ikki qatorda
- Xato chiqadi
> Bir nechta probel ekranda bitta probelga aylanadi.
```

## Topshiriqlar

### 1. Sahifaga nom bering · Oson

Skeletdagi `<title>` ni «Mening hobbim» ga o'zgartiring va `<body>` ichiga hobbingiz haqida `<h1>` sarlavha hamda bitta paragraf qo'shing.

```html
<!DOCTYPE html>
<html lang="uz">
  <head>
    <meta charset="UTF-8">
    <title>Document</title>
  </head>
  <body>

  </body>
</html>
```

```solution html
<!DOCTYPE html>
<html lang="uz">
  <head>
    <meta charset="UTF-8">
    <title>Mening hobbim</title>
  </head>
  <body>
    <h1>Men shaxmat o'ynashni yaxshi ko'raman</h1>
    <p>Har shanba kuni maktab to'garagida otam bilan shaxmat o'ynayman.</p>
  </body>
</html>
```

### 2. Yetishmayotgan qismlar · Oson

Quyidagi sahifada ikkita muhim narsa yetishmaydi: sahifa tili va harflar kodlashi. Ularni qo'shing.

```htm
<!DOCTYPE html>
<html>
  <head>
    <title>O'zbekiston shaharlari</title>
  </head>
  <body>
    <h1>Go'zal shaharlarimiz</h1>
  </body>
</html>
```

```solution html
<!DOCTYPE html>
<html lang="uz">
  <head>
    <meta charset="UTF-8">
    <title>O'zbekiston shaharlari</title>
  </head>
  <body>
    <h1>Go'zal shaharlarimiz</h1>
  </body>
</html>
```

### 3. Kesishgan teglar · O'rtacha

Bu kodda teglar kesishib ketgan va bitta teg umuman yopilmagan. Kodni to'g'rilang va chiroyli chekinish bilan qayta yozing.

```html
<!-- Bu kodda xato bor: teglar kesishgan -->
<body><h1>Mening do'stlarim</h1>
<p>Eng yaqin do'stim — <a href="https://uz.wikipedia.org">Jasur</p></a>
<p>U bilan futbol o'ynaymiz.
</body>
```

```solution html
<body>
  <h1>Mening do'stlarim</h1>
  <p>Eng yaqin do'stim — <a href="https://uz.wikipedia.org">Jasur</a></p>
  <p>U bilan futbol o'ynaymiz.</p>
</body>
```

### 4. Kitob javonim · O'rtacha

Skeletni yod olishni sinang: hech qayerdan ko'chirmasdan «Kitob javonim» sahifasini yozing. Unda `lang`, `charset`, `viewport`, `title` («Kitob javonim»), `<h1>` va o'qigan ikkita kitobingiz haqida ikkita paragraf bo'lsin.

```solution html
<!DOCTYPE html>
<html lang="uz">
  <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Kitob javonim</title>
  </head>
  <body>
    <h1>Men o'qigan kitoblar</h1>
    <p>«Sariq devni minib» — Xudoyberdi To'xtaboyev. Hashamning sarguzashtlari meni ko'p kuldirdi.</p>
    <p>«Shum bola» — G'afur G'ulom. Eski Toshkent hayoti haqida qiziqarli qissa.</p>
  </body>
</html>
```

### 5. Daraxtdan sahifa · Qiyin

Quyida sahifaning daraxti berilgan. Aynan shu tuzilishdagi sahifa yozing: elementlar tartibi va kim kimning ichida ekani bir xil bo'lsin. `<head>` da `description` tavsifi ham bo'lsin, `<head>` va `<body>` boshiga izoh yozing, chekinishga e'tibor bering.

```text
html (lang="uz")
├── head
│   ├── meta (charset)
│   ├── meta (viewport)
│   ├── meta (description)
│   └── title
└── body
    ├── h1
    ├── p
    │   └── a
    ├── hr
    └── p
```

```solution html
<!DOCTYPE html>
<html lang="uz">
  <!-- head: sahifa haqida ma'lumot -->
  <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="Maktab robototexnika to'garagi haqida sahifa">
    <title>Robototexnika to'garagi</title>
  </head>
  <!-- body: ekranda ko'rinadigan qism -->
  <body>
    <h1>Robototexnika to'garagi</h1>
    <p>Biz robotlar yasaymiz va ularni dasturlaymiz. Batafsil: <a href="https://uz.wikipedia.org/wiki/Robototexnika">Vikipediyada</a></p>
    <hr>
    <p>Mashg'ulotlar har seshanba va payshanba kuni soat 15:00 da.</p>
  </body>
</html>
```
