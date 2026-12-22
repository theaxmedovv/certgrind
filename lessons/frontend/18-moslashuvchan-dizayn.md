---
title: Moslashuvchan dizayn
part: css-zamonaviy
summary: viewport meta tegi, foiz va max-width, moslashuvchan rasmlar, media query, mobile-first yondashuv, clamp() bilan o'lchamlar
minutes: 35
---

Bugun saytlarning yarmidan ko'pi telefondan ochiladi. Kompyuterda chiroyli ko'ringan sahifa telefonda mayda, kesilgan yoki yon tomonga aylanadigan bo'lib qolsa — foydalanuvchi uni yopadi. **Moslashuvchan dizayn** (responsive design) — bitta sahifaning telefonda ham, planshetda ham, katta ekranda ham qulay ko'rinishi. Buning uchun yangi tag kerak emas: bir nechta qoida va **media query** yetarli.

## Qoidalar

1. Har bir sahifaning `<head>` qismida viewport meta tegi bo'lishi shart: `<meta name="viewport" content="width=device-width, initial-scale=1">`.
2. Qat'iy kenglik (`width: 900px`) o'rniga `max-width` va foizlardan foydalaning: `width: 100%; max-width: 900px;`.
3. Rasmlar qutidan chiqib ketmasligi uchun: `img { max-width: 100%; height: auto; }`.
4. **Mobile-first**: avval telefon uchun oddiy uslublar, keyin `@media (min-width: ...)` bilan katta ekranlar uchun qo'shimchalar.
5. Media query ichidagi qoidalar faqat shart bajarilganda ishlaydi va oddiy qoidalardan **keyin** yoziladi.
6. Chegara nuqtalari (breakpoints) qurilma nomiga emas, dizayn «buzilgan» joyga qarab tanlanadi. Ko'p ishlatiladiganlari: `640px`, `768px`, `1024px`.
7. Telefonda bosiladigan elementlar kamida 44×44px bo'lsin, matn esa 16px dan kichik bo'lmasin.
8. Sahifa telefonda **gorizontal aylanmasligi** kerak. Aylanayotgan bo'lsa — qaysidir element ekrandan keng.

## Viewport meta tegi

Bu tegsiz telefon brauzeri sahifani kompyuter ekrani deb o'ylaydi: uni 980px kenglikda chizib, keyin kichraytiradi — matn juda mayda bo'lib qoladi.

```htm
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Mening saytim</title>
</head>
```

* `width=device-width` — sahifa kengligi qurilma ekrani kengligiga teng;
* `initial-scale=1` — boshlang'ich kattalashtirish 100%.

## Foizlar, max-width va moslashuvchan rasmlar

```html
<style>
  .konteyner { width: 100%; max-width: 420px; margin: 0 auto; padding: 0 12px; box-sizing: border-box; font-family: Arial, sans-serif; }
  .qatiy { width: 600px; background-color: #fee2e2; padding: 8px; }
  img { max-width: 100%; height: auto; display: block; border-radius: 10px; }
</style>
<div class="konteyner">
  <p class="qatiy">width: 600px — telefonda ekrandan chiqib ketadi ❌</p>
  <p>Konteyner esa 420px dan oshmaydi, tor ekranda esa 100% bo'ladi ✅</p>
  <img src="/static/img/frontend/manzara.svg" alt="Manzara">
</div>
```

Ko'rinish panelidagi **Telefon** tugmasini bosing: qizil blok chegaradan chiqib ketdi, rasm va matn esa moslashdi.

## Media query

Media query — «agar ekran shunday bo'lsa, mana bu uslublarni qo'lla» degan shart:

```css
/* ekran kengligi 768px yoki undan katta bo'lsa */
@media (min-width: 768px) {
  .kartalar {
    grid-template-columns: repeat(3, 1fr);
  }
}
```

| Shart | Ma'nosi |
|---|---|
| `(min-width: 768px)` | Kenglik **kamida** 768px — katta ekranlar uchun |
| `(max-width: 767px)` | Kenglik **ko'pi bilan** 767px — kichik ekranlar uchun |
| `(orientation: landscape)` | Ekran yotiq holatda |
| `(prefers-color-scheme: dark)` | Foydalanuvchi qorong'i mavzuni tanlagan |

Quyidagi misolda ekran 500px dan keng bo'lsa fon va matn o'zgaradi. «To'liq» va «Telefon» tugmalarini almashtirib ko'ring:

```html
<style>
  .xabar { padding: 16px; border-radius: 10px; font-family: Arial, sans-serif; background-color: #fef3c7; }
  .xabar::after { content: "📱 Tor ekran (500px dan kichik)"; }
  @media (min-width: 500px) {
    .xabar { background-color: #dbeafe; }
    .xabar::after { content: "🖥️ Keng ekran (500px va undan katta)"; }
  }
</style>
<p class="xabar"></p>
```

## Mobile-first: telefondan boshlang

Avval telefon uchun yozing (odatda bitta ustun — eng sodda holat), keyin ekran kengaygan sari ustun qo'shing:

```html
<style>
  .kartalar { display: grid; grid-template-columns: 1fr; gap: 10px; font-family: Arial, sans-serif; }
  .kartalar div { padding: 18px; background-color: #ede9fe; border-radius: 10px; text-align: center; }
  @media (min-width: 480px) {
    .kartalar { grid-template-columns: repeat(2, 1fr); }
  }
  @media (min-width: 640px) {
    .kartalar { grid-template-columns: repeat(4, 1fr); }
  }
</style>
<div class="kartalar">
  <div>1</div><div>2</div><div>3</div><div>4</div>
</div>
```

Telefonda — 1 ustun, o'rta ekranda — 2, kengda — 4. Media query'lar **kichikdan kattaga** tartibda yozildi.

Menyu ham shunday: telefonda havolalar bir-birining ostida, keng ekranda bir qatorda:

```html
<style>
  nav { display: flex; flex-direction: column; gap: 6px; font-family: Arial, sans-serif; }
  nav a { padding: 12px; background-color: #0f766e; color: white; text-decoration: none; border-radius: 8px; text-align: center; }
  @media (min-width: 560px) {
    nav { flex-direction: row; justify-content: center; }
    nav a { padding: 8px 16px; }
  }
</style>
<nav>
  <a href="#">Bosh sahifa</a>
  <a href="#">Darslar</a>
  <a href="#">Aloqa</a>
</nav>
```

## clamp(): o'zi moslashadigan o'lcham

`clamp(eng kichik, xohlagan, eng katta)` — qiymat ekranga qarab o'zgaradi, lekin chegaradan chiqmaydi. Sarlavhalar uchun juda qulay:

```html
<style>
  h1 { font-family: Arial, sans-serif; font-size: clamp(1.5rem, 6vw, 3rem); margin: 0 0 8px; }
  .quti { padding: clamp(8px, 4vw, 32px); background-color: #ecfccb; border-radius: 10px; font-family: Arial, sans-serif; }
</style>
<h1>Moslashuvchan sarlavha</h1>
<div class="quti">Ichki bo'shliq ham ekranga qarab o'zgaradi.</div>
```

`vw` — ekran kengligining 1 foizi. `6vw` telefonda kichik, katta ekranda katta qiymat beradi; `clamp` esa uni 1.5rem dan kichik va 3rem dan katta bo'lishiga yo'l qo'ymaydi.

!!! tip "DevTools'da tekshirish"
    Brauzerda **F12** ni bosing, keyin telefon belgisini (**Ctrl+Shift+M**) tanlang. Yuqorida qurilmani (iPhone, Galaxy) yoki istalgan kenglikni tanlab, sahifangizni sinab ko'ring.

## Nima qilish kerak

1. Sahifangizning `<head>` qismida viewport meta tegi borligini tekshiring.
2. Asosiy mazmunni `max-width` va `margin: 0 auto` bilan konteynerga o'rang.
3. CSS boshiga `img { max-width: 100%; height: auto; }` qoidasini qo'shing.
4. Kartochkalar to'rini mobile-first qiling: avval 1 ustun, `@media (min-width: 640px)` da 2 ta, `@media (min-width: 1024px)` da 3 ta.
5. Menyuni telefonda ustun, keng ekranda qator qiling.
6. Sarlavha o'lchamini `clamp()` bilan bering.
7. DevTools'da 375px, 768px va 1280px kengliklarda tekshiring: gorizontal aylanish yo'qmi?

## O'zingizni tekshiring

```quiz
? Viewport meta tegi bo'lmasa, telefonda nima bo'ladi?
- Sahifa ochilmaydi
+ Sahifa kompyuter kengligida chizilib, kichraytiriladi — matn mayda bo'lib qoladi
- Hech narsa o'zgarmaydi
- Rasmlar ko'rinmaydi

? Rasmlar konteynerdan chiqib ketmasligi uchun qaysi qoida yoziladi?
- `img { width: 1000px; }`
+ `img { max-width: 100%; height: auto; }`
- `img { display: none; }`
- `img { overflow: hidden; }`

? `@media (min-width: 768px) { ... }` ichidagi qoidalar qachon ishlaydi?
- Ekran 768px dan tor bo'lganda
+ Ekran kengligi 768px yoki undan katta bo'lganda
- Faqat telefonlarda
- Har doim

? Mobile-first yondashuvda qaysi media query'lar ko'proq ishlatiladi?
+ `min-width` — kichik ekrandan boshlab kattasiga qo'shimchalar
- `max-width` — katta ekrandan boshlab
- `orientation`
- Media query umuman ishlatilmaydi

? `font-size: clamp(1rem, 5vw, 2rem);` qanday ishlaydi?
- Doim 5vw
+ 5vw ga teng, lekin 1rem dan kichik va 2rem dan katta bo'lmaydi
- Doim 1rem
- Faqat 2rem va 1rem orasida tasodifiy tanlanadi

? Telefonda sahifa yon tomonga aylanyapti. Sababi nima bo'lishi mumkin?
- Viewport meta tegi bor
+ Qaysidir elementning kengligi ekrandan katta, masalan `width: 800px`
- `max-width: 100%` yozilgan
- Media query kichikdan kattaga yozilgan
```

## Topshiriqlar

### 1. Moslashuvchan rasm · Oson

Rasm 900px kenglikda — telefonda ekrandan chiqib ketadi. Uni moslashuvchan qiling: konteynerdan keng bo'lmasin va nisbati saqlansin.

```html
<img class="banner" src="/static/img/frontend/manzara.svg" alt="Manzara" width="900" height="400">
```

```solution html
<style>
  .banner {
    max-width: 100%;
    height: auto;
    display: block;
  }
</style>
<img class="banner" src="/static/img/frontend/manzara.svg" alt="Manzara" width="900" height="400">
```

### 2. Konteyner · Oson

Maqolani konteynerga o'rang: kengligi 600px dan oshmasin, markazda tursin, telefonda chetlarida 16px bo'shliq qolsin.

```html
<article class="konteyner">
  <h2>Moslashuvchan dizayn</h2>
  <p>Bitta sahifa telefonda ham, kompyuterda ham qulay ko'rinishi kerak. Buning uchun konteyner, foizlar va media query ishlatiladi.</p>
</article>
```

```solution html
<style>
  .konteyner {
    max-width: 600px;
    margin: 0 auto;
    padding: 0 16px;
    font-family: Arial, sans-serif;
  }
</style>
<article class="konteyner">
  <h2>Moslashuvchan dizayn</h2>
  <p>Bitta sahifa telefonda ham, kompyuterda ham qulay ko'rinishi kerak. Buning uchun konteyner, foizlar va media query ishlatiladi.</p>
</article>
```

### 3. Ikki ustunli bo'lim · O'rtacha

Mobile-first usulida yozing: telefonda rasm va matn bir-birining ostida (1 ustun); ekran 600px va undan keng bo'lsa — yonma-yon, ikki teng ustun, vertikal bo'yicha markazda.

```html
<section class="bolim">
  <img src="/static/img/frontend/mushuk.svg" alt="Mushuk">
  <div>
    <h2>Bizning mushuk</h2>
    <p>Uning ismi Momiq. U sut ichishni va quyoshda yotishni yaxshi ko'radi.</p>
  </div>
</section>
```

```solution html
<style>
  .bolim {
    display: grid;
    grid-template-columns: 1fr;
    gap: 16px;
    font-family: Arial, sans-serif;
  }
  .bolim img {
    max-width: 100%;
    height: auto;
    display: block;
  }
  @media (min-width: 600px) {
    .bolim {
      grid-template-columns: 1fr 1fr;
      align-items: center;
    }
  }
</style>
<section class="bolim">
  <img src="/static/img/frontend/mushuk.svg" alt="Mushuk">
  <div>
    <h2>Bizning mushuk</h2>
    <p>Uning ismi Momiq. U sut ichishni va quyoshda yotishni yaxshi ko'radi.</p>
  </div>
</section>
```

### 4. Moslashuvchan menyu · O'rtacha

Menyuni moslashuvchan qiling: telefonda havolalar ustun bo'lib, butun kenglikda va bosish uchun qulay (kamida 44px balandlik); ekran 640px va undan keng bo'lsa — bir qatorda, o'ng tomonda, logotip esa chapda.

```html
<header>
  <div class="logo">Kafe «Navro'z»</div>
  <nav>
    <a href="#">Menyu</a>
    <a href="#">Narxlar</a>
    <a href="#">Manzil</a>
  </nav>
</header>
```

```solution html
<style>
  header {
    display: flex;
    flex-direction: column;
    gap: 10px;
    padding: 12px;
    background-color: #7c2d12;
    font-family: Arial, sans-serif;
  }
  .logo {
    color: white;
    font-weight: bold;
    font-size: 20px;
  }
  nav {
    display: flex;
    flex-direction: column;
    gap: 6px;
  }
  nav a {
    min-height: 44px;
    display: flex;
    align-items: center;
    justify-content: center;
    background-color: #9a3412;
    color: white;
    text-decoration: none;
    border-radius: 6px;
  }
  @media (min-width: 640px) {
    header {
      flex-direction: row;
      justify-content: space-between;
      align-items: center;
    }
    nav { flex-direction: row; }
    nav a { padding: 0 14px; }
  }
</style>
<header>
  <div class="logo">Kafe «Navro'z»</div>
  <nav>
    <a href="#">Menyu</a>
    <a href="#">Narxlar</a>
    <a href="#">Manzil</a>
  </nav>
</header>
```

### 5. Moslashuvchan sahifa · Qiyin

Butun sahifani mobile-first usulida moslashuvchan qiling:

* konteyner: `max-width: 960px`, markazda, chetlarda bo'shliq;
* sarlavha (`h1`) o'lchami `clamp()` bilan: kamida 1.75rem, ko'pi bilan 3rem;
* xizmatlar kartochkalari: telefonda 1 ustun, `min-width: 600px` da 2 ustun, `min-width: 900px` da 4 ustun;
* `aside` (aksiya) telefonda kartochkalardan keyin chiqsin; `min-width: 900px` da sahifa ikki qismga bo'linsin: chapda `main` (3fr), o'ngda `aside` (1fr);
* rasmlar moslashuvchan.

```html
<div class="konteyner">
  <h1>Sport markazi</h1>
  <div class="sahifa">
    <main>
      <img src="/static/img/frontend/manzara.svg" alt="Sport zali">
      <div class="xizmatlar">
        <div>Futbol</div>
        <div>Suzish</div>
        <div>Kurash</div>
        <div>Shaxmat</div>
      </div>
    </main>
    <aside>🔥 Aksiya: birinchi oy 50% chegirma!</aside>
  </div>
</div>
```

```solution html
<style>
  .konteyner {
    max-width: 960px;
    margin: 0 auto;
    padding: 0 16px;
    font-family: Arial, sans-serif;
  }
  h1 { font-size: clamp(1.75rem, 6vw, 3rem); }
  img {
    max-width: 100%;
    height: auto;
    display: block;
    border-radius: 10px;
  }
  .sahifa {
    display: grid;
    gap: 16px;
  }
  .xizmatlar {
    display: grid;
    grid-template-columns: 1fr;
    gap: 10px;
    margin-top: 12px;
  }
  .xizmatlar div {
    padding: 16px;
    background-color: #e0f2fe;
    border-radius: 8px;
    text-align: center;
  }
  aside {
    padding: 16px;
    background-color: #fef3c7;
    border-radius: 10px;
  }
  @media (min-width: 600px) {
    .xizmatlar { grid-template-columns: repeat(2, 1fr); }
  }
  @media (min-width: 900px) {
    .xizmatlar { grid-template-columns: repeat(4, 1fr); }
    .sahifa { grid-template-columns: 3fr 1fr; }
  }
</style>
<div class="konteyner">
  <h1>Sport markazi</h1>
  <div class="sahifa">
    <main>
      <img src="/static/img/frontend/manzara.svg" alt="Sport zali">
      <div class="xizmatlar">
        <div>Futbol</div>
        <div>Suzish</div>
        <div>Kurash</div>
        <div>Shaxmat</div>
      </div>
    </main>
    <aside>🔥 Aksiya: birinchi oy 50% chegirma!</aside>
  </div>
</div>
```
