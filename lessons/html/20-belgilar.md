---
title: Belgilar, emoji, kodlash va til
part: sifat
summary: HTML maxsus belgilari (entity) — kichik, katta, ampersand, uzilmaydigan probel va boshqalar; matematik, valyuta va strelka belgilari; emoji; UTF-8 kodlash; lang atributi va til kodlari; URL kodlash
minutes: 25
w3s: html_entities html_symbols html_emojis html_charset html_languages html_urlencode
---

Ba'zi belgilarni HTML'da to'g'ridan-to'g'ri yozib bo'lmaydi: `<` belgisini brauzer teg boshlanishi deb tushunadi. Bunday belgilar maxsus yozuv — **entity** bilan yoziladi. Bu darsda belgilar, emoji, matn kodlashi, til kodlari va URL'dagi belgilar o'rganiladi.

## Qoidalar

1. Entity `&` bilan boshlanib `;` bilan tugaydi: `&lt;` — `<`, `&gt;` — `>`, `&amp;` — `&`.
2. Entity nomi bilan (`&copy;`) yoki raqami bilan (`&#169;`) yoziladi. Nom eslab qolishga oson, raqam esa hamma belgida bor.
3. `&nbsp;` — uzilmaydigan probel: ikki so'z orasida qator bo'linmaydi.
4. Sahifa kodlashi doim **UTF-8**: `<meta charset="UTF-8">`. Shunda o'zbek, rus, arab harflari va emoji to'g'ri ko'rinadi.
5. Sahifa tili `<html lang="uz">` da, ichidagi boshqa tildagi parcha — o'z `lang` atributida: `<p lang="en">`.
6. URL'da faqat lotin harflari, raqamlar va bir nechta belgi bo'ladi; qolganlari `%` va ikki belgili kod bilan yoziladi: probel — `%20`.

## Maxsus belgilar (entity)

| Belgi | Nomi bilan | Raqami bilan | Ma'nosi |
|---|---|---|---|
| `<` | `&lt;` | `&#60;` | Kichik |
| `>` | `&gt;` | `&#62;` | Katta |
| `&` | `&amp;` | `&#38;` | Va (ampersand) |
| `"` | `&quot;` | `&#34;` | Qo'shtirnoq |
| `'` | `&apos;` | `&#39;` | Apostrof |
| `©` | `&copy;` | `&#169;` | Mualliflik huquqi |
| `®` | `&reg;` | `&#174;` | Ro'yxatdan o'tgan belgi |
| | `&nbsp;` | `&#160;` | Uzilmaydigan probel |

```html
<p>HTML'da paragraf shunday yoziladi: &lt;p&gt;Matn&lt;/p&gt;</p>
<p>Tom &amp; Jerry</p>
<p>&copy; 2026 Bilimdon. Hamma huquqlar himoyalangan.</p>
<p>Narxi: 10&nbsp;000&nbsp;so'm — bu raqam ikki qatorga bo'linmaydi.</p>
<p>Ko'p&nbsp;&nbsp;&nbsp;&nbsp;probel — &amp;nbsp; bilan.</p>
```

* `&lt;p&gt;` sahifada `<p>` bo'lib ko'rinadi, teg sifatida ishlamaydi;
* `&nbsp;` bilan bir nechta probel ketma-ket chiqadi (oddiy probellar bittaga qisqaradi).

### Harf ustidagi belgilar

Ba'zi tillarda harf ustiga belgi qo'yiladi. Buni birlashtiruvchi belgi bilan yozish mumkin: harf + `&#768;` (ustiga chiziq) kabi:

```html
<p>a&#768; — a&#769; — a&#770; — a&#771;</p>
<p>O&#768; — O&#769; — O&#770; — O&#771;</p>
```

## Belgilar: matematika, valyuta, strelka

Klaviaturada yo'q belgilar ham entity yoki raqam bilan yoziladi:

| Belgi | Kod | Belgi | Kod |
|---|---|---|---|
| ∀ | `&forall;` | € | `&euro;` |
| ∑ | `&sum;` | £ | `&pound;` |
| √ | `&radic;` | ¥ | `&yen;` |
| ∞ | `&infin;` | ₽ | `&#8381;` |
| × | `&times;` | ← | `&larr;` |
| ÷ | `&divide;` | → | `&rarr;` |
| ≠ | `&ne;` | ↑ | `&uarr;` |
| ≤ ≥ | `&le;` `&ge;` | ↓ | `&darr;` |
| π | `&pi;` | ♥ | `&hearts;` |

```html
<p>5 &times; 4 = 20, 20 &divide; 4 = 5</p>
<p>&radic;16 = 4, &pi; &asymp; 3.14, x &ne; 0, a &le; b</p>
<p>&sum; — yig'indi, &infin; — cheksizlik</p>
<p>Narxlar: 10 &euro;, 8 &pound;, 1500 &yen;</p>
<p>&larr; Orqaga | Oldinga &rarr;</p>
<p>&hearts; &spades; &clubs; &diams;</p>
```

## Emoji

Emoji — bu ham belgi, xuddi `A` harfi kabi. UTF-8 kodlashda ularni to'g'ridan-to'g'ri yozish yoki raqami bilan yozish mumkin:

```html
<p style="font-size: 40px;">&#128512; &#128516; &#128525; &#128151;</p>
<p style="font-size: 40px;">😀 📚 🎨 🚀</p>
<p>Emoji matn bo'lgani uchun <span style="font-size: 30px;">✅</span> uning o'lchami font-size bilan o'zgaradi.</p>
```

* `&#128512;` — 😀 belgisining raqami;
* emoji ko'rinishi qurilmaga bog'liq: Windows, Android va iPhone'da biroz farq qiladi.

## Kodlash: UTF-8

Kompyuter har bir belgini raqam sifatida saqlaydi. Qaysi belgiga qaysi raqam mos kelishi — **kodlash** (character set):

| Kodlash | Belgilar soni | Izoh |
|---|---|---|
| ASCII | 128 | Faqat ingliz harflari, raqamlar, belgilar |
| ANSI (Windows-1252) | 256 | G'arbiy Yevropa tillari |
| ISO-8859-1 | 256 | HTML4 dagi odatiy kodlash |
| **UTF-8** | Million+ | Dunyodagi hamma tillar va emoji; HTML5 da odatiy |

```htm
<meta charset="UTF-8">
```

Kodlash noto'g'ri bo'lsa, harflar o'rnida g'alati belgilar chiqadi: «O‘zbekiston» o'rniga «Oâ€˜zbekiston». Bunda ikki narsani tekshiring: faylni muharrir UTF-8 da saqlaganini va `<meta charset="UTF-8">` borligini.

## Til kodlari

`lang` atributi sahifa yoki element tilini bildiradi. Bu ekran o'qish dasturlariga so'zlarni to'g'ri talaffuz qilishga, brauzerlarga tarjima taklif qilishga, qidiruv tizimlariga tilni aniqlashga yordam beradi.

| Til | Kod | Til | Kod |
|---|---|---|---|
| O'zbek | `uz` | Ingliz | `en` |
| Rus | `ru` | Turk | `tr` |
| Qozoq | `kk` | Arab | `ar` |
| Tojik | `tg` | Nemis | `de` |

Kodga mamlakat ham qo'shilishi mumkin: `en-US` (AQSH inglizchasi), `en-GB` (Britaniya), `uz-Cyrl` (o'zbek, kirill yozuvi).

```html
<p lang="uz">Assalomu alaykum!</p>
<p lang="en">Hello!</p>
<p lang="ru">Здравствуйте!</p>
<p lang="ar" dir="rtl">مرحبا</p>
```

Arab tilida yozuv o'ngdan chapga, shuning uchun `dir="rtl"` ham qo'shilgan.

## URL kodlash

URL (sahifa manzili) faqat ASCII belgilaridan iborat bo'ladi. Boshqa belgilar `%` va o'n oltilik kod bilan yoziladi — bu **URL kodlash**:

| Belgi | Kodi |
|---|---|
| probel | `%20` (yoki forma ma'lumotida `+`) |
| `'` | `%27` |
| `ʻ` (o'zbek tutuq belgisi) | `%CA%BB` |
| `ü` | `%C3%BC` |
| `?` | `%3F` |
| `&` | `%26` |

```html
<p><a href="https://uz.wikipedia.org/wiki/O%CA%BBzbekiston" target="_blank">Oʻzbekiston (Vikipediya)</a></p>
<p>Manzildagi <code>%CA%BB</code> — «ʻ» belgisi.</p>
```

Brauzer ko'pincha bu ishni o'zi bajaradi: manzil qatoriga «Oʻzbekiston» yozsangiz, u yuborishda kodlaydi. Forma yuborilganda ham maydon qiymatlari avtomatik kodlanadi.

## Nima qilish kerak

1. Saytingiz pastki qismiga `&copy;` bilan mualliflik qatorini yozing.
2. Biror sahifada HTML teglarini `&lt;` va `&gt;` bilan ko'rsating (masalan, «`<h1>` — sarlavha»).
3. Narxlar va telefon raqamlarida `&nbsp;` ishlating, shunda ular ikki qatorga bo'linmaydi.
4. Sahifangizga mavzuga mos 2–3 ta emoji qo'shing.
5. Boshqa tildagi iqtibosga to'g'ri `lang` atributini qo'ying.

## O'zingizni tekshiring

```quiz
? `<` belgisini sahifada ko'rsatish uchun nima yoziladi?
+ `&lt;`
- `&gt;`
- `&less;`
- `%3C`

? `&copy;` qaysi belgini beradi?
- ®
+ ©
- ™
- &

? Uzilmaydigan probel qaysi?
- `&space;`
+ `&nbsp;`
- `%20`
- `&sp;`

? Hamma tillar va emoji uchun qaysi kodlash ishlatiladi?
- ASCII
- ISO-8859-1
+ UTF-8
- ANSI

? Rus tilidagi paragraf uchun to'g'ri atribut?
- `lang="rus"`
+ `lang="ru"`
- `language="ru"`
- `lang="russian"`

? URL'da probel qanday yoziladi?
- `&nbsp;`
+ `%20`
- `_`
- `\s`
```

## Topshiriqlar

### 1. Teglarni ko'rsatish · Oson

Paragraf yozing: «Rasm qo'yish uchun `<img>` tegi, havola uchun `<a>` tegi ishlatiladi». Teglar sahifada matn sifatida ko'rinsin.

```solution html
<p>Rasm qo'yish uchun &lt;img&gt; tegi, havola uchun &lt;a&gt; tegi ishlatiladi.</p>
```

### 2. Matematik misollar · Oson

Uchta misol yozing: ko'paytirish (×), bo'lish (÷) va ildiz (√). Entity'lar bilan.

```solution html
<p>7 &times; 8 = 56</p>
<p>81 &divide; 9 = 9</p>
<p>&radic;49 = 7</p>
```

### 3. Pastki qism · O'rtacha

Sayt pastki qismini yozing: mualliflik belgisi, «Bilimdon®» nomi, telefon raqami `&nbsp;` bilan (bo'linmasin) va «Yuqoriga ↑» havolasi.

```solution html
<footer>
  <p>&copy; 2026 Bilimdon&reg;</p>
  <p>Telefon: +998&nbsp;71&nbsp;000&nbsp;00&nbsp;00</p>
  <p><a href="#">Yuqoriga &uarr;</a></p>
</footer>
```

### 4. Ko'p tilli salomlashuv · O'rtacha

To'rt tilda salomlashuv ro'yxatini yozing: o'zbek, ingliz, rus va arab. Har bir bandda to'g'ri `lang` atributi, arab tilida `dir="rtl"`. Har bir band boshida mos emoji (bayroq yoki 👋).

```solution html
<ul>
  <li lang="uz">👋 Salom!</li>
  <li lang="en">👋 Hello!</li>
  <li lang="ru">👋 Привет!</li>
  <li lang="ar" dir="rtl">👋 مرحبا</li>
</ul>
```

### 5. Belgilar jadvali · Qiyin

Jadval yozing: ustunlar «Belgi», «Nomi bilan», «Raqami bilan», «Ma'nosi». Kamida 6 ta qator: `<`, `>`, `&`, `©`, `€`, `→`. «Nomi bilan» va «Raqami bilan» ustunlarida kod **matn sifatida** ko'rinsin (masalan, `&amp;lt;` deb yozing — sahifada `&lt;` chiqadi). Jadvalga `<caption>` va chegaralar bering.

```solution html
<style>
  table, th, td { border: 1px solid gray; border-collapse: collapse; padding: 6px; }
</style>
<table>
  <caption>HTML maxsus belgilari</caption>
  <tr><th>Belgi</th><th>Nomi bilan</th><th>Raqami bilan</th><th>Ma'nosi</th></tr>
  <tr><td>&lt;</td><td>&amp;lt;</td><td>&amp;#60;</td><td>Kichik</td></tr>
  <tr><td>&gt;</td><td>&amp;gt;</td><td>&amp;#62;</td><td>Katta</td></tr>
  <tr><td>&amp;</td><td>&amp;amp;</td><td>&amp;#38;</td><td>Va</td></tr>
  <tr><td>&copy;</td><td>&amp;copy;</td><td>&amp;#169;</td><td>Mualliflik huquqi</td></tr>
  <tr><td>&euro;</td><td>&amp;euro;</td><td>&amp;#8364;</td><td>Yevro</td></tr>
  <tr><td>&rarr;</td><td>&amp;rarr;</td><td>&amp;#8594;</td><td>O'ngga strelka</td></tr>
</table>
```
