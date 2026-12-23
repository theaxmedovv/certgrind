---
title: Kod elementlari va semantik teglar
part: tuzilma
summary: Kompyuter kodi uchun teglar — code, kbd, samp, var, pre; semantik teglar — header, nav, main, section, article, aside, footer, figure, figcaption, time, mark; dialog oynasi; details va summary — ochiladigan blok
minutes: 30
w3s: html_computercode_elements html5_semantic_elements html5_dialog html_details
---

Semantik teg — o'z nomi bilan mazmunini aytadigan teg. `<div>` hech narsa demaydi, `<nav>` esa «bu menyu», `<article>` esa «bu maqola» deydi. Bu darsda kompyuter kodi uchun teglar, semantik teglar va ikkita foydali element — `<dialog>` va `<details>` o'rganiladi.

## Qoidalar

1. Kod — `<code>`, klaviatura tugmasi — `<kbd>`, dastur natijasi — `<samp>`, o'zgaruvchi — `<var>`. Ko'p qatorli kod `<pre><code>...</code></pre>` ichida yoziladi.
2. Mazmunga mos semantik teg tanlang: menyu — `<nav>`, maqola — `<article>`, yon panel — `<aside>`. Faqat mos teg bo'lmasa `<div>` ishlating.
3. `<main>` sahifada **bitta** bo'ladi va unda faqat shu sahifaning asosiy mazmuni turadi.
4. `<article>` boshqa saytga alohida ko'chirilsa ham tushunarli bo'ladigan mazmun uchun: yangilik, blog posti, izoh.
5. Rasm va uning tagidagi izoh — `<figure>` va `<figcaption>`.
6. `<details>` ichidagi mazmun `<summary>` bosilganda ochiladi. `<dialog>` — sahifa ustida ochiladigan oyna, `open` atributi bilan ko'rinadi.

## Kompyuter kodi uchun teglar

| Teg | Nima uchun | Ko'rinishi |
|---|---|---|
| `<code>` | Dastur kodi | Monospace shrift |
| `<kbd>` | Klaviatura tugmasi | Monospace shrift |
| `<samp>` | Dastur chiqargan natija | Monospace shrift |
| `<var>` | O'zgaruvchi (matematika yoki dasturda) | Kursiv |
| `<pre>` | Formatlangan matn: probellar saqlanadi | Monospace shrift |

```html
<p>Saqlash uchun <kbd>Ctrl</kbd> + <kbd>S</kbd> ni bosing.</p>
<p>Python'da chiqarish: <code>print("Salom")</code></p>
<p>Dastur natijasi: <samp>Fayl topilmadi.</samp></p>
<p>To'rtburchak yuzi: <var>S</var> = <var>a</var> &times; <var>b</var></p>
<pre><code>for i in range(3):
    print(i)</code></pre>
```

* `<kbd>` — foydalanuvchi bosadigan tugmalar;
* `<pre><code>` — ko'p qatorli kod: chekinishlar va qatorlar saqlanadi.

## Semantik teglar

Semantik teglar nima beradi:

* **qidiruv tizimlari** sahifaning qaysi qismi asosiy ekanini tushunadi;
* **ekran o'qish dasturlari** menyuga yoki asosiy mazmunga to'g'ridan-to'g'ri o'ta oladi;
* **dasturchilar** kodni tez o'qiydi: `<div id="nav">` o'rniga `<nav>`.

| Teg | Ma'nosi |
|---|---|
| `<header>` | Sahifa yoki bo'lim boshi |
| `<nav>` | Asosiy navigatsiya havolalari |
| `<main>` | Sahifaning asosiy mazmuni |
| `<section>` | Mavzuli bo'lim (odatda sarlavhasi bilan) |
| `<article>` | Mustaqil mazmun: maqola, post, izoh |
| `<aside>` | Asosiy mazmunga yondosh: yon panel, izoh |
| `<footer>` | Sahifa yoki bo'lim oxiri |
| `<figure>`, `<figcaption>` | Rasm (sxema, kod) va uning izohi |
| `<time>` | Sana yoki vaqt |
| `<mark>` | Belgilangan matn |

```html
<header>
  <h1>Maktab yangiliklari</h1>
  <nav>
    <a href="#">Bosh sahifa</a> | <a href="#">Sport</a> | <a href="#">Fan</a>
  </nav>
</header>
<main>
  <article>
    <h2>Futbol bo'yicha g'alaba</h2>
    <p><time datetime="2026-12-20">20-dekabr</time> kuni 7-A sinf jamoasi shahar chempionatida g'olib bo'ldi.</p>
    <footer>Muallif: sport to'garagi</footer>
  </article>
  <aside>
    <h3>Bilasizmi?</h3>
    <p>Maktabimiz jamoasi 3 yil ketma-ket finalga chiqmoqda.</p>
  </aside>
</main>
<footer>&copy; 2026 45-maktab</footer>
```

* `<header>` va `<footer>` faqat sahifada emas, `<article>` ichida ham bo'lishi mumkin;
* `<time datetime="2026-12-20">` — mashinalar uchun aniq sana, odamlar uchun «20-dekabr».

### section va article

* `<section>` — mavzu bo'yicha guruh: «Yangiliklar», «Aloqa», «Biz haqimizda».
* `<article>` — mustaqil bir narsa: bitta yangilik, bitta post.

Ular bir-birining ichida bo'lishi mumkin: «Yangiliklar» `section` i ichida bir nechta `article`, yoki uzun `article` ichida bir nechta `section`.

### figure va figcaption

```html
<figure>
  <img src="/static/img/frontend/manzara.svg" alt="Chimyon tog'lari" style="max-width: 100%;">
  <figcaption>1-rasm. Chimyon tog'lari, qish.</figcaption>
</figure>
```

## dialog — oyna

`<dialog>` sahifa ustida ochiladigan oyna. `open` atributi bo'lsa — ko'rinadi, bo'lmasa — yashirin:

```html
<dialog open>
  <p>Saytimizga xush kelibsiz!</p>
  <form method="dialog">
    <button>Yopish</button>
  </form>
</dialog>
<p>Oynani «Yopish» bilan yoping.</p>
```

`<form method="dialog">` ichidagi tugma bosilganda oyna yopiladi — buning uchun JavaScript kerak emas.

Oynani ochish uchun odatda JavaScript ishlatiladi (bu yerda ishlamaydi, faqat ko'ring):

```htm
<dialog id="oyna">Salom!</dialog>
<button onclick="document.getElementById('oyna').showModal()">Ochish</button>
```

`showModal()` oynani sahifaning o'rtasida ochadi va orqa fonni bosib bo'lmaydigan qiladi.

## details va summary

`<details>` — bosilganda ochiladigan blok. `<summary>` — uning doim ko'rinadigan sarlavhasi:

```html
<details>
  <summary>HTML nima?</summary>
  <p>HTML — veb sahifalar tuzilishini yozadigan belgilash tili.</p>
</details>
<details open>
  <summary>CSS nima?</summary>
  <p>CSS — sahifa ko'rinishini belgilaydigan til. Bu blok open atributi bilan ochiq turibdi.</p>
</details>
```

* `<summary>` `<details>` ning birinchi elementi bo'ladi;
* `open` atributi — blok boshidan ochiq;
* savol-javob (FAQ) sahifalari uchun qulay.

## Nima qilish kerak

1. Saytingizdagi `<div>` larni ko'rib chiqing va mosini semantik teg bilan almashtiring: `header`, `nav`, `main`, `footer`.
2. Har bir maqola yoki yangilikni `<article>` ga oling, sanasini `<time>` bilan yozing.
3. Rasmlarni izohi bilan `<figure>` va `<figcaption>` ga oling.
4. «Ko'p beriladigan savollar» bo'limini `<details>` va `<summary>` bilan yasang.
5. Klaviatura qisqartmalarini `<kbd>` bilan, kod parchalarini `<code>` bilan yozing.

## O'zingizni tekshiring

```quiz
? Klaviatura tugmasini yozish uchun qaysi teg?
- `<code>`
+ `<kbd>`
- `<key>`
- `<samp>`

? Sahifada nechta `<main>` bo'ladi?
+ Bitta
- Ikkita
- Istalgancha
- Har bir `<section>` da bittadan

? Blog posti uchun eng mos teg qaysi?
- `<div>`
- `<aside>`
+ `<article>`
- `<nav>`

? Rasm tagidagi izoh qaysi teg bilan yoziladi?
- `<caption>`
+ `<figcaption>`
- `<alt>`
- `<summary>`

? `<details>` ning doim ko'rinadigan sarlavhasi qaysi teg?
- `<title>`
- `<legend>`
+ `<summary>`
- `<header>`

? `<dialog>` qachon ko'rinadi?
- Har doim
+ `open` atributi bo'lsa yoki JavaScript ochsa
- Sahifa yuklanganda 5 soniyadan keyin
- Faqat telefonda
```

## Topshiriqlar

### 1. Qisqartmalar · Oson

Uchta klaviatura qisqartmasini yozing: nusxa olish (Ctrl+C), qo'yish (Ctrl+V), bekor qilish (Ctrl+Z). Tugmalar `<kbd>` bilan.

```solution html
<p>Nusxa olish: <kbd>Ctrl</kbd> + <kbd>C</kbd></p>
<p>Qo'yish: <kbd>Ctrl</kbd> + <kbd>V</kbd></p>
<p>Bekor qilish: <kbd>Ctrl</kbd> + <kbd>Z</kbd></p>
```

### 2. Savol-javob · Oson

Uchta savol-javobni `<details>` bilan yozing. Birinchisi boshidan ochiq bo'lsin.

```solution html
<details open>
  <summary>Dars nechida boshlanadi?</summary>
  <p>Soat 8:30 da.</p>
</details>
<details>
  <summary>Kutubxona qachon ishlaydi?</summary>
  <p>Har kuni 9:00 dan 17:00 gacha.</p>
</details>
<details>
  <summary>To'garaklarga qanday yozilish mumkin?</summary>
  <p>Sinf rahbaringizga murojaat qiling.</p>
</details>
```

### 3. Div'dan semantikaga · O'rtacha

Quyidagi kodni semantik teglar bilan qayta yozing: div'larni mos teg bilan almashtiring.

```html
<div class="sarlavha"><h1>Blog</h1></div>
<div class="menyu"><a href="#">Bosh sahifa</a> | <a href="#">Postlar</a></div>
<div class="asosiy">
  <div class="post"><h2>Birinchi post</h2><p>Matn.</p></div>
</div>
<div class="pastki">&copy; 2026</div>
```

```solution html
<header><h1>Blog</h1></header>
<nav><a href="#">Bosh sahifa</a> | <a href="#">Postlar</a></nav>
<main>
  <article><h2>Birinchi post</h2><p>Matn.</p></article>
</main>
<footer>&copy; 2026</footer>
```

### 4. Kod namunasi · O'rtacha

Dars sahifasi qismini yozing: `<figure>` ichida `<pre><code>` bilan uch qatorli HTML kod (teglarni `&lt;` va `&gt;` bilan yozing), `<figcaption>` «1-misol. Paragraf va havola», keyin `<samp>` bilan natija.

```solution html
<figure>
  <pre><code>&lt;p&gt;Salom!&lt;/p&gt;
&lt;a href="#"&gt;Havola&lt;/a&gt;
&lt;br&gt;</code></pre>
  <figcaption>1-misol. Paragraf va havola</figcaption>
</figure>
<p>Natija: <samp>Salom! Havola</samp></p>
```

### 5. Yangiliklar sahifasi · Qiyin

Semantik teglar bilan sahifa yozing:

* `<header>` — sayt nomi va `<nav>` menyu;
* `<main>` ichida `<section>` «So'nggi yangiliklar», uning ichida ikkita `<article>`; har birida sarlavha, `<time datetime>` bilan sana va paragraf;
* bitta maqolada `<figure>` va `<figcaption>`;
* `<aside>` — «Tez-tez beriladigan savollar», ichida bitta `<details>`;
* `<footer>` — mualliflik.

```solution html
<header>
  <h1>Maktab hayoti</h1>
  <nav><a href="#">Bosh sahifa</a> | <a href="#">Yangiliklar</a> | <a href="#">Aloqa</a></nav>
</header>
<main>
  <section>
    <h2>So'nggi yangiliklar</h2>
    <article>
      <h3>Qishki ta'til</h3>
      <p><time datetime="2026-12-28">28-dekabr</time></p>
      <p>Qishki ta'til 28-dekabrdan boshlanadi.</p>
    </article>
    <article>
      <h3>Tog'ga sayohat</h3>
      <p><time datetime="2026-12-15">15-dekabr</time></p>
      <figure>
        <img src="/static/img/frontend/manzara.svg" alt="Tog'lar" style="max-width: 100%;">
        <figcaption>Sayohatdan surat.</figcaption>
      </figure>
      <p>8-sinf o'quvchilari Chimyonga sayohat qildi.</p>
    </article>
  </section>
  <aside>
    <h2>Tez-tez beriladigan savollar</h2>
    <details>
      <summary>Ta'til qachon tugaydi?</summary>
      <p>10-yanvarda.</p>
    </details>
  </aside>
</main>
<footer>&copy; 2026 45-maktab</footer>
```
