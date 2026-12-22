---
title: Semantik teglar
part: html-tuzilma
summary: header, nav, main, section, article, aside, footer; div va span; blok va qator elementlar; time, address, details
minutes: 25
---

Shu paytgacha sahifani sarlavha, paragraf va ro'yxatlardan yig'dik. Haqiqiy saytda esa yana katta qismlar bor: shapka (logotip va menyu), asosiy mazmun, yon panel, pastki qism. HTML'da ular uchun **semantik** — ya'nosi bor — teglar mavjud. Ular sahifani ekranda o'zgartirmaydi, lekin brauzer, Google va ekran o'quvchi dasturlarga sahifaning qaysi qismi nima ekanini aytadi.

## Qoidalar

1. Tegni **ko'rinishi** uchun emas, **ma'nosi** uchun tanlang: ko'rinishni CSS hal qiladi.
2. Sahifa qismlari: `<header>` — shapka, `<nav>` — asosiy menyu, `<main>` — asosiy mazmun, `<footer>` — pastki qism. `<main>` sahifada faqat **bitta** bo'ladi.
3. `<section>` — o'z sarlavhasi bor mavzuiy bo'lim; `<article>` — alohida olib ham tushunarli bo'lgan mazmun (yangilik, maqola, kartochka); `<aside>` — asosiy mazmunga qo'shimcha yon ma'lumot.
4. `<div>` va `<span>` — ma'nosiz «qutilar». Ularni mos semantik teg bo'lmagandagina ishlating: `<div>` — blok uchun, `<span>` — matn ichidagi bo'lak uchun.
5. **Blok** elementlar yangi qatordan boshlanadi va butun kenglikni egallaydi (`<p>`, `<h1>`, `<div>`, `<ul>`); **qator** (inline) elementlar matn oqimida turadi (`<a>`, `<strong>`, `<span>`, `<img>`).
6. Qator element ichiga blok element qo'yilmaydi: `<span><p>…</p></span>` — xato.
7. Sana va vaqt `<time datetime="2026-09-02">` bilan, aloqa ma'lumotlari `<address>` bilan belgilanadi.
8. Tayyor sahifani [validator.w3.org](https://validator.w3.org/) da tekshiring — xatosiz sahifa barcha brauzerlarda bir xil ishlaydi.

## Nega semantika kerak?

Quyidagi ikki kod ekranda **bir xil** ko'rinadi. Lekin birinchisida hamma narsa `<div>`, ikkinchisida esa har bir qismning nomi bor:

```htm
<div class="shapka">
  <div class="logo">Bilimdon</div>
  <div class="menyu">…</div>
</div>
<div class="mazmun">…</div>
<div class="past">© 2026</div>
```

```htm
<header>
  <p>Bilimdon</p>
  <nav>…</nav>
</header>
<main>…</main>
<footer>© 2026</footer>
```

Ikkinchi kodda:

* ekran o'quvchi dastur «menyuga o'tish» yoki «asosiy mazmunga o'tish» buyrug'ini bajara oladi;
* Google sahifaning asosiy mazmuni qayerdaligini aniq biladi va uni qidiruvda yaxshiroq ko'rsatadi;
* kodni o'qigan dasturchi (bir oydan keyin — o'zingiz!) sahifa tuzilishini darhol tushunadi.

## Sahifa tuzilishi

Ko'pchilik saytlar shunday qurilgan:

```text
┌──────────────── header ────────────────┐
│  logotip              nav (menyu)      │
├──────────── main ───────────┬─ aside ──┤
│  section / article          │ yon      │
│  section / article          │ ma'lumot │
├──────────────── footer ────────────────┤
│  aloqa, mualliflik huquqi              │
└────────────────────────────────────────┘
```

Endi shu tuzilishni HTML'da yozamiz. CSS hali yo'q, shuning uchun qismlar ustma-ust turadi — joylashuvni keyingi darslarda qilamiz:

```html
<header>
  <h1>Kitobxon</h1>
  <nav>
    <a href="index.html">Bosh sahifa</a> |
    <a href="kitoblar.html">Kitoblar</a> |
    <a href="aloqa.html">Aloqa</a>
  </nav>
</header>

<main>
  <section>
    <h2>Yangi kitoblar</h2>
    <article>
      <h3>O'tkan kunlar</h3>
      <p>Abdulla Qodiriyning o'zbek adabiyotidagi birinchi romani.</p>
    </article>
    <article>
      <h3>Shum bola</h3>
      <p>G'afur G'ulomning kulgili va hayotiy qissasi.</p>
    </article>
  </section>
  <aside>
    <h2>Bilasizmi?</h2>
    <p>Dunyodagi eng katta kutubxona — AQSh Kongress kutubxonasi.</p>
  </aside>
</main>

<footer>
  <p>&copy; 2026 Kitobxon</p>
</footer>
```

## section, article, aside — qaysi birini tanlash kerak?

| Teg | Savol | Misol |
|---|---|---|
| `<article>` | Bu qismni boshqa saytga olib o'tsam ham tushunarlimi? | Yangilik, blog posti, mahsulot kartochkasi, sharh |
| `<section>` | Bu sahifaning sarlavhali mavzuiy bo'limimi? | «Biz haqimizda», «Xizmatlar», «Aloqa» |
| `<aside>` | Bu asosiy mavzuga qo'shimcha, yon ma'lumotmi? | «Bilasizmi?», reklama, mashhur maqolalar |
| `<div>` | Hech biriga mos kelmaydimi va faqat bezash uchunmi? | CSS uchun qo'shimcha o'ram |

## Blok va qator elementlar

Quyidagi misoldagi `<style>` qismi har bir elementning chegarasini qizil punktir bilan ko'rsatadi (bu CSS — keyin o'rganamiz). Qarang: blok elementlar butun kenglikni egallaydi, qator elementlar esa matn ichida faqat kerakli joyni:

```html
<style>
  * { outline: 1px dashed red; }
</style>
<h2>Sarlavha — blok</h2>
<p>Paragraf ham blok. Ichida <strong>qalin so'z</strong>, <a href="https://kun.uz">havola</a> va <span>span</span> — qator elementlar.</p>
<div>Div — blok element</div>
<span>Span 1</span> <span>Span 2</span> — yonma-yon turadi
```

`<div>` va `<span>` o'zi hech narsa qilmaydi. Ular CSS bilan biror qismni bezash kerak bo'lganda «o'ram» sifatida ishlatiladi:

```html
<p>Bugun havo <span style="color: crimson; font-weight: bold;">juda issiq</span>: +38°C.</p>
```

## Yana bir nechta foydali teg

```html
<article>
  <h3>Yangi o'quv yili boshlandi</h3>
  <p><time datetime="2026-09-02">2-sentabr, 2026</time></p>
  <p>Maktabimizda 120 nafar birinchi sinf o'quvchisi saf tortdi.</p>
</article>

<address>
  Toshkent sh., Chilonzor tumani, 15-maktab<br>
  <a href="tel:+998712345678">+998 71 234 56 78</a>
</address>

<details>
  <summary>HTML nimaning qisqartmasi?</summary>
  <p>HyperText Markup Language — gipermatnli belgilash tili.</p>
</details>
```

* `<time datetime="…">` — odam o'qiydigan sanani kompyuter ham tushunadi (kalendar, qidiruv uchun);
* `<address>` — aloqa ma'lumotlari;
* `<details>` va `<summary>` — bosilganda ochiladigan qism. JavaScript'siz ishlaydi — «Savol-javob» bo'limlari uchun ajoyib. Savolni bosib ko'ring!

## Nima qilish kerak

1. Oldingi darslarda yasagan sahifalaringizdan birini oching (masalan, `index.html`).
2. Sahifa qismlarini qog'ozda chizing: qaysi biri shapka, menyu, asosiy mazmun, pastki qism?
3. Logotip va menyuni `<header>` ga, menyu havolalarini `<nav>` ga oling.
4. Asosiy mazmunni `<main>` ga, uning ichidagi bo'limlarni `<section>` yoki `<article>` ga oling — har birining o'z sarlavhasi bo'lsin.
5. Pastga `<footer>` qo'shing: `&copy;`, yil va ismingiz.
6. Sahifani [validator.w3.org](https://validator.w3.org/#validate_by_input) da tekshiring va barcha xatolarni tuzating.
7. `F12` → **Elements** da sahifa daraxtini ko'ring: endi u qanchalik tushunarli bo'ldi?

## O'zingizni tekshiring

```quiz
? Sahifaning asosiy mazmuni qaysi tegga yoziladi?
- `<body>`
- `<section>`
+ `<main>`
- `<article>`
> `<main>` sahifada bitta bo'ladi va unda faqat shu sahifaga xos asosiy mazmun turadi.

? Blogdagi bitta post uchun qaysi teg eng mos?
+ `<article>`
- `<aside>`
- `<nav>`
- `<span>`
> Post alohida olinganda ham tushunarli — bu `<article>`.

? Qaysi biri **qator** (inline) element?
- `<p>`
- `<div>`
+ `<span>`
- `<h2>`

? Saytning asosiy menyusi qaysi tegga olinadi?
- `<menu>`
+ `<nav>`
- `<header>` ning o'zi kifoya
- `<aside>`

? «Bilasizmi?» kabi qo'shimcha yon ma'lumot uchun qaysi teg?
- `<footer>`
- `<main>`
+ `<aside>`
- `<details>`

? Qaysi kod **noto'g'ri**?
- `<p><span>matn</span></p>`
+ `<span><p>matn</p></span>`
- `<div><p>matn</p></div>`
- `<article><p>matn</p></article>`
> Qator element (`<span>`) ichiga blok element (`<p>`) qo'yilmaydi.
```

## Topshiriqlar

### 1. Div'larni almashtiring · Oson

Quyidagi koddagi `<div>` larni mos semantik teglar bilan almashtiring.

```html
<div>
  <h1>Mening blogim</h1>
</div>
<div>
  <p>Bugun HTML'ni o'rgandim!</p>
</div>
<div>
  <p>&copy; 2026 Aziza</p>
</div>
```

```solution html
<header>
  <h1>Mening blogim</h1>
</header>
<main>
  <p>Bugun HTML'ni o'rgandim!</p>
</main>
<footer>
  <p>&copy; 2026 Aziza</p>
</footer>
```

### 2. Blog posti · Oson

Bitta blog postini `<article>` sifatida yozing: `<h2>` sarlavha, `<time>` bilan sana (`datetime` atributi bilan) va ikkita paragraf.

```solution html
<article>
  <h2>Birinchi veb sahifam</h2>
  <p><time datetime="2026-12-20">20-dekabr, 2026</time></p>
  <p>Bugun men o'zim haqimda birinchi veb sahifani yaratdim.</p>
  <p>Unda rasm, havolalar va ro'yxat bor. Ertaga uni CSS bilan bezayman!</p>
</article>
```

### 3. Savol-javob · O'rtacha

«Ko'p beriladigan savollar» bo'limini yasang: `<section>` ichida `<h2>` va uchta `<details>`/`<summary>` (savol — javob). Birinchi savol sahifa ochilganda ochiq tursin (`open` atributi).

```solution html
<section>
  <h2>Ko'p beriladigan savollar</h2>
  <details open>
    <summary>To'garak qachon bo'ladi?</summary>
    <p>Har seshanba va payshanba soat 15:00 da.</p>
  </details>
  <details>
    <summary>Kompyuter olib kelish kerakmi?</summary>
    <p>Yo'q, informatika xonasidagi kompyuterlardan foydalanamiz.</p>
  </details>
  <details>
    <summary>Qatnashish pullikmi?</summary>
    <p>Yo'q, to'garak bepul.</p>
  </details>
</section>
```

### 4. Yangilik sahifasi · O'rtacha

Bitta yangilik sahifasining tuzilishini yozing: `<header>` (sayt nomi va `<nav>` da uchta havola), `<main>` ichida yangilik (`<article>` — sarlavha, sana, matn) va `<aside>` («Bilasizmi?» faktlari), oxirida `<footer>` (`<address>` bilan aloqa).

```solution html
<header>
  <h1>Maktab yangiliklari</h1>
  <nav>
    <a href="index.html">Bosh sahifa</a> |
    <a href="yangiliklar.html">Yangiliklar</a> |
    <a href="aloqa.html">Aloqa</a>
  </nav>
</header>
<main>
  <article>
    <h2>Robototexnika musobaqasida g'alaba</h2>
    <p><time datetime="2026-11-15">15-noyabr, 2026</time></p>
    <p>Maktabimiz jamoasi viloyat musobaqasida birinchi o'rinni egalladi.</p>
  </article>
  <aside>
    <h2>Bilasizmi?</h2>
    <p>«Robot» so'zi chex tilidan olingan va «mehnat» degan ma'noni bildiradi.</p>
  </aside>
</main>
<footer>
  <address>
    15-maktab, Toshkent sh.<br>
    <a href="mailto:info@maktab15.uz">info@maktab15.uz</a>
  </address>
</footer>
```

### 5. To'liq semantik sahifa · Qiyin

«Sport to'garagi» saytining bosh sahifasini to'liq skelet bilan, faqat semantik teglar yordamida quring:

* `<header>`: logotip rasmi (`/static/img/frontend/avatar.svg`, 48 piksel) va sayt nomi `<h1>`, `<nav>` ichida ro'yxat ko'rinishidagi menyu (`<ul>`);
* `<main>`: «Mashg'ulotlar» `<section>` i va ichida ikkita `<article>` (har birida `<h3>`, `<time>` va paragraf); «Murabbiylar» `<section>` i jadval bilan;
* `<aside>`: «Eslatma» va bitta `<details>` savol-javob;
* `<footer>`: `<address>` va mualliflik qatori;
* sarlavha darajalari to'g'ri: bitta `<h1>`, bo'limlar `<h2>`, maqolalar `<h3>`;
* bitta `<span>` matn ichida to'g'ri ishlatilgan.

```solution html
<!DOCTYPE html>
<html lang="uz">
  <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Sport to'garagi</title>
  </head>
  <body>
    <header>
      <img src="/static/img/frontend/avatar.svg" alt="Sport to'garagi logotipi" width="48">
      <h1>Sport to'garagi</h1>
      <nav>
        <ul>
          <li><a href="index.html">Bosh sahifa</a></li>
          <li><a href="jadval.html">Jadval</a></li>
          <li><a href="aloqa.html">Aloqa</a></li>
        </ul>
      </nav>
    </header>

    <main>
      <section>
        <h2>Mashg'ulotlar</h2>
        <article>
          <h3>Futbol</h3>
          <p><time datetime="2026-12-23T15:00">23-dekabr, 15:00</time></p>
          <p>Stadionda mashg'ulot. Sport kiyimi va <span>suv</span> olib keling.</p>
        </article>
        <article>
          <h3>Basketbol</h3>
          <p><time datetime="2026-12-24T16:00">24-dekabr, 16:00</time></p>
          <p>Sport zalida jamoaviy o'yin.</p>
        </article>
      </section>

      <section>
        <h2>Murabbiylar</h2>
        <table>
          <tr>
            <th scope="col">Ism</th>
            <th scope="col">Sport turi</th>
          </tr>
          <tr>
            <td>Rustam Aliyev</td>
            <td>Futbol</td>
          </tr>
          <tr>
            <td>Nodira Saidova</td>
            <td>Basketbol</td>
          </tr>
        </table>
      </section>
    </main>

    <aside>
      <h2>Eslatma</h2>
      <p>Mashg'ulotdan 10 daqiqa oldin keling.</p>
      <details>
        <summary>Qanday yozilsa bo'ladi?</summary>
        <p>Sinf rahbaringizga ayting yoki sport zaliga keling.</p>
      </details>
    </aside>

    <footer>
      <address>
        15-maktab sport zali, Toshkent sh.<br>
        <a href="tel:+998712345678">+998 71 234 56 78</a>
      </address>
      <p>&copy; 2026 Sport to'garagi</p>
    </footer>
  </body>
</html>
```
