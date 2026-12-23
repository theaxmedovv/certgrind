---
title: Iqtiboslar va izohlar
part: asoslar
summary: blockquote, q, abbr, address, cite, bdo — iqtibos va manba teglari; HTML izohlari va ulardan foydalanish
minutes: 20
w3s: html_quotation_elements html_comments
---

Boshqa manbadan olingan gap, qisqartma, manzil yoki asar nomi uchun HTML'da alohida teglar bor. Izohlar esa kodga eslatma yozish uchun kerak — ular sahifada ko'rinmaydi.

## Qoidalar

1. Uzun iqtibos (alohida blok) — `<blockquote>`, qisqa iqtibos (gap ichida) — `<q>`.
2. `<blockquote>` ning manbasi `cite` atributida yoziladi; brauzer uni ko'rsatmaydi, lekin u qidiruv tizimlari uchun foydali.
3. Qisqartma `<abbr>` bilan yoziladi, to'liq nomi `title` atributida.
4. Asar (kitob, kino, rasm) nomi — `<cite>`, aloqa ma'lumotlari — `<address>`.
5. Izoh `<!--` bilan boshlanib `-->` bilan tugaydi. Izoh ichidagi hamma narsa sahifada ko'rinmaydi.
6. Izohlarga parol yoki maxfiy ma'lumot yozmang: sahifa kodini (**Ctrl+U**) istalgan kishi ko'ra oladi.

## Iqtibos teglari

| Teg | Nima uchun |
|---|---|
| `<blockquote>` | Boshqa manbadan olingan uzun parcha, chetdan surilib ko'rsatiladi |
| `<q>` | Qisqa iqtibos, brauzer qo'shtirnoq qo'yadi |
| `<abbr>` | Qisqartma (`title` da to'liq nomi) |
| `<address>` | Muallif yoki egasining aloqa ma'lumotlari |
| `<cite>` | Asar nomi (kursiv ko'rinadi) |
| `<bdo>` | Matn yo'nalishini o'zgartiradi (`dir="rtl"` — o'ngdan chapga) |

```html
<p>Alisher Navoiy shunday degan:</p>
<blockquote cite="https://uz.wikipedia.org/wiki/Alisher_Navoiy">
  Olim bo'lsang, olam seniki.
</blockquote>
<p>Ustoz aytdi: <q>Bilim — eng katta boylik</q>.</p>
```

Bu yerda `<blockquote>` alohida blok bo'lib, chapdan surilgan holda chiqdi; `<q>` esa gap ichida qo'shtirnoq bilan chiqdi.

### abbr, address, cite va bdo

```html
<p><abbr title="Birlashgan Millatlar Tashkiloti">BMT</abbr> 1945-yilda tashkil topgan.</p>
<address>
  Muallif: Aziz Karimov<br>
  Email: aziz@example.uz<br>
  Toshkent, O'zbekiston
</address>
<p><cite>Mehrobdan chayon</cite> — Abdulla Qodiriy romani.</p>
<p><bdo dir="rtl">Bu matn o'ngdan chapga yozilgan.</bdo></p>
```

* `<abbr>` ustiga sichqonchani olib boring — to'liq nomi chiqadi;
* `<address>` odatda kursiv ko'rinadi va yangi qatordan boshlanadi;
* `<cite>` — asar nomi, kursiv;
* `<bdo dir="rtl">` — harflar tartibini teskari qiladi.

## Izohlar

Izoh — kod ichidagi eslatma. Brauzer uni ko'rsatmaydi:

```html
<!-- Bu izoh: sahifada ko'rinmaydi -->
<p>Bu paragraf ko'rinadi.</p>
<!-- <p>Bu paragraf vaqtincha o'chirilgan.</p> -->
<p>Bu ham ko'rinadi.</p>
```

Izohlar nima uchun kerak:

* kodning qaysi qismi nima qilishini yozib qo'yish (keyin o'zingiz yoki boshqalar tushunishi uchun);
* kodni o'chirmasdan vaqtincha yashirish;
* xatoni qidirishda kod bo'laklarini birma-bir o'chirib ko'rish.

Izoh bir necha qatorli bo'lishi mumkin:

```html
<!--
  Sahifa: Bosh sahifa
  Muallif: 7-A sinf
-->
<h1>Xush kelibsiz!</h1>
<p>Bugun <!-- shu so'z vaqtincha yashirilgan: juda --> issiq kun.</p>
```

Oxirgi misolda izoh paragraf ichida, gapning o'rtasida turibdi — bu ham mumkin.

## Nima qilish kerak

1. Sahifangizga sevimli iqtibosingizni `<blockquote>` bilan qo'shing va `cite` atributida manbasini yozing.
2. Paragraf ichida qisqa iqtibosni `<q>` bilan yozing.
3. Bitta qisqartmani (masalan, IT, BMT, HTML) `<abbr title="...">` bilan yozing.
4. Sahifa oxirida `<address>` bilan aloqa ma'lumotlaringizni yozing (haqiqiy telefon yoki manzil emas, namuna).
5. Kodning har bir asosiy qismi oldiga izoh yozing: `<!-- Sarlavha -->`, `<!-- Iqtibos -->`.

## O'zingizni tekshiring

```quiz
? Uzun iqtibos uchun qaysi teg?
+ `<blockquote>`
- `<q>`
- `<cite>`
- `<quote>`

? `<q>` tegi nima qiladi?
- Matnni o'chiradi
+ Qisqa iqtibosni qo'shtirnoq ichida ko'rsatadi
- Savol belgisini qo'yadi
- Matnni kursiv qiladi

? Qisqartmaning to'liq nomi qayerda yoziladi?
- `<abbr>` ichida, qavsda
+ `title` atributida
- `cite` atributida
- `alt` atributida

? HTML izohi qanday yoziladi?
- `// izoh`
- `/* izoh */`
+ `<!-- izoh -->`
- `# izoh`

? Izoh ichidagi matn sahifada ko'rinadimi?
- Ha, kichik harflar bilan
+ Yo'q, faqat sahifa kodida ko'rinadi
- Faqat sichqoncha ustiga borganda
- Faqat telefonda

? Asar nomi uchun qaysi teg?
- `<address>`
- `<abbr>`
+ `<cite>`
- `<bdo>`
```

## Topshiriqlar

### 1. Qisqartmalar · Oson

Uchta qisqartmani `<abbr>` bilan yozing: HTML (HyperText Markup Language), CSS (Cascading Style Sheets), IT (Axborot texnologiyalari). Har birini alohida paragrafda.

```solution html
<p><abbr title="HyperText Markup Language">HTML</abbr> — sahifa tuzilishi.</p>
<p><abbr title="Cascading Style Sheets">CSS</abbr> — sahifa ko'rinishi.</p>
<p><abbr title="Axborot texnologiyalari">IT</abbr> — kelajak kasbi.</p>
```

### 2. Izoh qo'shish · Oson

Quyidagi koddagi ikkinchi paragrafni o'chirmasdan, izoh ichiga olib yashiring. Kodning boshiga «Mening sahifam» degan izoh yozing.

```html
<h1>Yangiliklar</h1>
<p>Ertaga dars soat 9 da.</p>
<p>Bu e'lon eskirgan.</p>
```

```solution html
<!-- Mening sahifam -->
<h1>Yangiliklar</h1>
<p>Ertaga dars soat 9 da.</p>
<!-- <p>Bu e'lon eskirgan.</p> -->
```

### 3. Mashhur iqtibos · O'rtacha

Iqtibos sahifasini yozing: `h2` sarlavha, `<blockquote>` (manbasi `cite` atributida), uning ostida muallif va asar nomi bitta paragrafda — asar nomi `<cite>` bilan.

```solution html
<h2>Kun iqtibosi</h2>
<blockquote cite="https://uz.wikipedia.org/wiki/Zahiriddin_Muhammad_Bobur">
  Har kimki vafo qilsa, vafo topgusidur.
</blockquote>
<p>— Zahiriddin Muhammad Bobur, <cite>Boburnoma</cite></p>
```

### 4. Aloqa bloki · O'rtacha

Sahifa oxiriga aloqa bloki qo'shing: `h3` «Biz bilan bog'laning», `<address>` ichida maktab nomi, manzil, telefon va email — har biri yangi qatordan. `<address>` dan oldin izoh yozing: «Aloqa ma'lumotlari».

```solution html
<h3>Biz bilan bog'laning</h3>
<!-- Aloqa ma'lumotlari -->
<address>
  45-maktab<br>
  Toshkent, Yunusobod tumani<br>
  Telefon: +998 71 000 00 00<br>
  Email: maktab45@example.uz
</address>
```

### 5. Kitob taqrizi · Qiyin

Kitob haqida taqriz sahifasi yozing:

* `h1` — sarlavha, ichida asar nomi `<cite>` bilan;
* paragraf: taqriz, ichida qisqa iqtibos `<q>` va bitta qisqartma `<abbr>`;
* `<blockquote>` — kitobdan uzunroq parcha, `cite` bilan;
* `<address>` — taqriz muallifi;
* har bir qismdan oldin izoh.

```solution html
<!-- Sarlavha -->
<h1>Taqriz: <cite>Sariq devni minib</cite></h1>
<!-- Taqriz matni -->
<p>Xudoyberdi To'xtaboyevning bu kitobi <abbr title="O'zbekiston">O'zR</abbr> maktablarida eng ko'p o'qiladi. Bosh qahramon Hoshimjon <q>Men sehrli qalpoq topdim!</q> deb hammani hayratga soladi.</p>
<!-- Kitobdan parcha -->
<blockquote cite="https://uz.wikipedia.org/wiki/Sariq_devni_minib">
  Qalpoqni kiyib olgan odam ko'rinmay qoladi. Hoshimjon buni bilib, juda xursand bo'ldi.
</blockquote>
<!-- Muallif -->
<address>Taqriz muallifi: Bobur Aliyev, 7-B sinf</address>
```
