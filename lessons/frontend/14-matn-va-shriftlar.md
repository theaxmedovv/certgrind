---
title: Matn va shriftlar
part: css-asoslari
summary: font-family va zaxira shriftlar, Google Fonts, o'lcham, qalinlik, qator oralig'i, tekislash, matn bezaklari, havola holatlari, ro'yxat markerlari
minutes: 25
---

Sahifadagi ma'lumotning katta qismi — matn. Uni qanday shriftda, qanday o'lchamda va qatorlar orasida qancha joy bilan yozish sahifani o'qishga yoqimli yoki aksincha, charchatadigan qiladi. Bu san'at **tipografiya** deyiladi. Bu darsda CSS'ning matn bilan ishlaydigan xususiyatlarini o'rganamiz.

## Qoidalar

1. `font-family` da bir nechta shrift vergul bilan yoziladi: birinchisi topilmasa — keyingisi. Oxirida doim umumiy oila turadi: `sans-serif`, `serif` yoki `monospace`.
2. Nomida probel bor shrift qo'shtirnoqqa olinadi: `"Times New Roman"`.
3. Asosiy matn o'lchami 16px (`1rem`) dan kichik bo'lmasin; o'lchamlarni `rem` da bering.
4. Qator oralig'i `line-height` birliksiz son bilan beriladi: matn uchun `1.5`–`1.7`.
5. Qalinlik `font-weight` bilan: `400` — oddiy, `700` — qalin. Sarlavhalar odatda `600`–`800`.
6. Google Fonts shrifti `<head>` dagi `<link>` bilan ulanadi va keyin `font-family` da nomi bilan ishlatiladi.
7. Saytda ko'pi bilan **ikkita** shrift oilasi bo'lsin: biri sarlavhalar uchun, biri matn uchun.
8. Havola holatlari shu tartibda yoziladi: `:link`, `:visited`, `:hover`, `:active`. Tagidagi chiziqni olib tashlasangiz, havolani boshqa usulda (rang, qalinlik) ajratib turing.

## font-family va zaxira shriftlar

Brauzer faqat foydalanuvchining kompyuterida **bor** shriftni ko'rsata oladi. Shuning uchun bir nechta variant yoziladi:

```html
<style>
  .a { font-family: Arial, Helvetica, sans-serif; }
  .b { font-family: Georgia, "Times New Roman", serif; }
  .c { font-family: "Courier New", monospace; }
  .d { font-family: "Comic Sans MS", cursive; }
  .e { font-family: "Bunday Shrift Yoq", sans-serif; }
</style>
<p class="a">sans-serif — «tirnoqsiz», ekranda o'qish oson: Arial, Helvetica</p>
<p class="b">serif — «tirnoqli», kitob va gazetalardagidek: Georgia</p>
<p class="c">monospace — har bir harf bir xil kenglikda: kod uchun</p>
<p class="d">cursive — qo'lyozmaga o'xshash</p>
<p class="e">Birinchi shrift topilmadi — brauzer sans-serif ni oldi</p>
```

## Google Fonts: chiroyli shriftlar

[fonts.google.com](https://fonts.google.com) saytida minglab bepul shrift bor. Shriftni tanlab, **Get embed code** tugmasini bossangiz, `<link>` kodi beriladi. U `<head>` ga qo'yiladi, keyin shrift CSS'da ishlatiladi:

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;800&display=swap" rel="stylesheet">
<style>
  h2 { font-family: "Nunito", sans-serif; font-weight: 800; }
  p { font-family: "Nunito", sans-serif; }
</style>
<h2>Nunito shrifti</h2>
<p>Internet bo'lmasa, brauzer zaxira shriftni — sans-serif ni ko'rsatadi.</p>
```

!!! tip "Lotin harflari"
    Shrift tanlaganda o'zbekcha matn bilan sinab ko'ring: `O'zbekiston, g'alaba, sho'rva`. Kirill yozuvi kerak bo'lsa, shriftda **Cyrillic** to'plami borligini tekshiring.

## O'lcham, qalinlik va uslub

```html
<style>
  body { font-family: Arial, sans-serif; }
  .kichik { font-size: 0.875rem; }
  .oddiy { font-size: 1rem; }
  .katta { font-size: 1.5rem; }
  .yengil { font-weight: 300; }
  .qalin { font-weight: 700; }
  .kursiv { font-style: italic; }
  .qisqa { font: italic 700 1.25rem Georgia, serif; }
</style>
<p class="kichik">0.875rem — izohlar uchun</p>
<p class="oddiy">1rem — asosiy matn</p>
<p class="katta">1.5rem — kichik sarlavha</p>
<p class="yengil">font-weight: 300 — yengil</p>
<p class="qalin">font-weight: 700 — qalin</p>
<p class="kursiv">font-style: italic — kursiv</p>
<p class="qisqa">font qisqa yozuvi: uslub, qalinlik, o'lcham, shrift</p>
```

## Tekislash va bezash

| Xususiyat | Qiymatlar | Nima qiladi |
|---|---|---|
| `text-align` | `left`, `center`, `right`, `justify` | Qatorlarni tekislaydi |
| `text-decoration` | `underline`, `line-through`, `none` | Chiziq qo'shadi yoki olib tashlaydi |
| `text-transform` | `uppercase`, `lowercase`, `capitalize` | Harflar registrini o'zgartiradi |
| `letter-spacing` | `2px`, `0.1em` | Harflar orasidagi masofa |
| `text-indent` | `2em` | Xatboshi — birinchi qator chekinishi |
| `text-shadow` | `2px 2px 4px gray` | Matn soyasi |

```html
<style>
  body { font-family: Arial, sans-serif; }
  .sarlavha { text-transform: uppercase; letter-spacing: 4px; text-align: center; color: #0f766e; }
  .soya { font-size: 2rem; font-weight: 800; text-shadow: 3px 3px 0 #fbbf24; text-align: center; }
  .xatboshi { text-indent: 2em; text-align: justify; }
  .eski { text-decoration: line-through; color: gray; }
</style>
<p class="sarlavha">Yangiliklar</p>
<p class="soya">Bilimdon</p>
<p class="xatboshi">Bu paragrafning birinchi qatori ichkariga surilgan, qatorlar esa ikki tomondan tekislangan — xuddi kitobdagidek. Uzunroq matnda bu ayniqsa yaxshi ko'rinadi.</p>
<p><span class="eski">50 000 so'm</span> 35 000 so'm</p>
```

## Qator oralig'i va matn kengligi

Juda zich qatorlar va juda uzun satrlar o'qishni qiyinlashtiradi. Ko'z bir qatordan keyingisiga o'tishda adashadi:

```html
<style>
  p { font-family: Georgia, serif; font-size: 1rem; }
  .zich { line-height: 1; }
  .qulay { line-height: 1.7; max-width: 40ch; }
</style>
<p class="zich">line-height: 1 — qatorlar bir-biriga yopishib qolgan. Bunday matnni uzoq o'qish charchatadi, ko'z keyingi qatorni topishda adashadi.</p>
<p class="qulay">line-height: 1.7 va max-width: 40ch — qatorlar orasida havo bor, satr uzunligi esa 40 ta belgidan oshmaydi. Bunday matn yengil o'qiladi.</p>
```

`ch` — bitta «0» belgisining kengligi. Matn uchun qulay satr uzunligi 45–75 belgi, ya'ni `max-width: 65ch` atrofida.

## Havolalarni bezash

Havolaning to'rt holati bor va ular **shu tartibda** yoziladi (eslab qolish uchun: **L**o**V**e **HA**te):

```html
<style>
  a:link { color: #2563eb; text-decoration: none; font-weight: bold; }
  a:visited { color: #7c3aed; }
  a:hover { text-decoration: underline; }
  a:active { color: #dc2626; }
</style>
<p>Bu <a href="https://uz.wikipedia.org">havola</a> tagida chiziqsiz, lekin qalin va rangli — matndan ajralib turadi. Ustiga olib boring va bosib turing.</p>
```

* `:link` — hali ochilmagan havola;
* `:visited` — ochilgan havola;
* `:hover` — sichqoncha ustida;
* `:active` — bosilib turgan paytda.

## Ro'yxat markerlari

```html
<style>
  .yoq { list-style: none; padding-left: 0; }
  .kvadrat { list-style-type: square; }
  .rim { list-style-type: upper-roman; }
  .rangli li::marker { color: crimson; font-weight: bold; }
  .emoji { list-style: none; padding-left: 0; }
  .emoji li::before { content: "✅ "; }
</style>
<ul class="yoq"><li>Markersiz</li><li>ro'yxat</li></ul>
<ul class="kvadrat"><li>Kvadrat</li><li>markerlar</li></ul>
<ol class="rim"><li>Rim</li><li>raqamlari</li></ol>
<ol class="rangli"><li>Rangli</li><li>raqamlar</li></ol>
<ul class="emoji"><li>Uy vazifasi</li><li>Kitob o'qish</li></ul>
```

## Nima qilish kerak

1. [fonts.google.com](https://fonts.google.com) da ikkita shrift tanlang: sarlavhalar uchun (masalan, *Nunito* yoki *Montserrat*) va matn uchun (*Inter*, *Roboto*).
2. Berilgan `<link>` kodini sahifangizning `<head>` qismiga qo'ying.
3. `style.css` da `body` ga matn shriftini, `h1, h2, h3` ga sarlavha shriftini bering — zaxira shrift bilan.
4. `body` ga `line-height: 1.6;` va matn rangi bering; asosiy mazmunga `max-width: 65ch` qo'ying.
5. Havolalar uchun to'rt holatni LVHA tartibida yozing.
6. Sahifani telefon kengligida (DevTools'dagi telefon belgisi) tekshiring: matn o'qiladimi?

## O'zingizni tekshiring

```quiz
? `font-family: "Open Sans", Arial, sans-serif;` da Open Sans topilmasa nima bo'ladi?
- Matn ko'rinmaydi
+ Arial ishlatiladi, u ham bo'lmasa — istalgan sans-serif shrift
- Brauzer xato beradi
- Times New Roman ishlatiladi
> Brauzer ro'yxatdan birinchi mavjud shriftni oladi.

? Kod yozish uchun qaysi umumiy shrift oilasi mos?
- `serif`
- `cursive`
+ `monospace`
- `fantasy`

? Matn uchun qulay qator oralig'i qaysi?
- `line-height: 0.5;`
- `line-height: 1;`
+ `line-height: 1.6;`
- `line-height: 5;`

? Matnni katta harflarga aylantiradigan xususiyat qaysi?
- `font-variant: big;`
+ `text-transform: uppercase;`
- `text-decoration: uppercase;`
- `font-size: upper;`

? Havola holatlarining to'g'ri tartibi qaysi?
- `:hover`, `:link`, `:active`, `:visited`
+ `:link`, `:visited`, `:hover`, `:active`
- `:active`, `:hover`, `:visited`, `:link`
- Tartib muhim emas
> Aniqligi bir xil, shuning uchun keyingisi g'olib — tartib buzilsa, `:hover` ishlamay qolishi mumkin.

? Ro'yxat markerlarini olib tashlash uchun nima yoziladi?
+ `list-style: none;`
- `marker: none;`
- `text-decoration: none;`
- `display: none;`
> `display: none` butun ro'yxatni yashirib qo'yadi.
```

## Topshiriqlar

### 1. Shriftlar · Oson

Sahifa matni sans-serif shriftda (zaxiralari bilan), qator oralig'i 1.6; sarlavha esa serif shriftda bo'lsin.

```html
<h1>Mening kundaligim</h1>
<p>Bugun maktabda CSS'da shriftlar bilan ishlashni o'rgandik. Endi sahifam ancha chiroyli ko'rinadi.</p>
```

```solution html
<style>
  body {
    font-family: Arial, Helvetica, sans-serif;
    line-height: 1.6;
  }
  h1 {
    font-family: Georgia, "Times New Roman", serif;
  }
</style>
<h1>Mening kundaligim</h1>
<p>Bugun maktabda CSS'da shriftlar bilan ishlashni o'rgandik. Endi sahifam ancha chiroyli ko'rinadi.</p>
```

### 2. Afisha sarlavhasi · Oson

Sarlavhani katta harflarga aylantiring, harflar orasini 6px qiling, markazga tekislang va rangli soya bering.

```html
<h1>Maktab konserti</h1>
```

```solution html
<style>
  h1 {
    text-transform: uppercase;
    letter-spacing: 6px;
    text-align: center;
    color: #1e3a8a;
    text-shadow: 3px 3px 0 #93c5fd;
    font-family: Arial, sans-serif;
  }
</style>
<h1>Maktab konserti</h1>
```

### 3. Havolalar · O'rtacha

Paragrafdagi havolalarni bezang: tagida chiziq yo'q, rangli va qalin; ochilganlari boshqa rangda; sichqoncha ustida chiziq paydo bo'ladi va rang o'zgaradi; bosib turilganda qizil. Holatlar to'g'ri tartibda yozilsin.

```html
<p>Foydali saytlar: <a href="https://uz.wikipedia.org">Vikipediya</a>, <a href="https://developer.mozilla.org">MDN</a> va <a href="https://www.w3schools.com">W3Schools</a>.</p>
```

```solution html
<style>
  a:link {
    color: #0d9488;
    text-decoration: none;
    font-weight: bold;
  }
  a:visited { color: #6d28d9; }
  a:hover {
    color: #0f766e;
    text-decoration: underline;
  }
  a:active { color: red; }
</style>
<p>Foydali saytlar: <a href="https://uz.wikipedia.org">Vikipediya</a>, <a href="https://developer.mozilla.org">MDN</a> va <a href="https://www.w3schools.com">W3Schools</a>.</p>
```

### 4. Bezakli ro'yxatlar · O'rtacha

Ikkita ro'yxatni bezang: vazifalar ro'yxatida standart markerlar o'rniga har bir band oldida «⭐ » chiqsin (markerlarsiz, chap bo'shliqsiz); tartibli ro'yxatda esa raqamlar rangli va qalin bo'lsin (`::marker`).

```html
<ul class="vazifalar">
  <li>Uy vazifasini bajarish</li>
  <li>Kitob o'qish</li>
  <li>Sport</li>
</ul>
<ol class="reyting">
  <li>Aziza</li>
  <li>Bobur</li>
  <li>Madina</li>
</ol>
```

```solution html
<style>
  .vazifalar {
    list-style: none;
    padding-left: 0;
  }
  .vazifalar li::before { content: "⭐ "; }
  .reyting li::marker {
    color: #ea580c;
    font-weight: bold;
  }
</style>
<ul class="vazifalar">
  <li>Uy vazifasini bajarish</li>
  <li>Kitob o'qish</li>
  <li>Sport</li>
</ul>
<ol class="reyting">
  <li>Aziza</li>
  <li>Bobur</li>
  <li>Madina</li>
</ol>
```

### 5. Maqola tipografiyasi · Qiyin

Quyidagi maqolaga to'liq tipografiya yozing:

* Google Fonts'dan ikkita shrift: sarlavhalar uchun *Nunito* (800), matn uchun *Inter* (400) — har birida zaxira shrift;
* matn `1.0625rem`, qator oralig'i 1.7, matn bloki `max-width: 65ch` va markazda;
* sarlavhalar o'lchami `rem` da: `h1` — 2.25rem, `h2` — 1.5rem;
* birinchi paragraf (`lead` klassi) kattaroq va kulrang, uning birinchi harfi (`::first-letter`) katta va rangli;
* iqtibos: kursiv, chap tomonda rangli chegara, ichki bo'shliq;
* `code` — monospace shrift va och fon;
* havolalar — LVHA tartibida.

```html
<article>
  <h1>Veb sahifa qanday ishlaydi?</h1>
  <p class="lead">Har kuni ochadigan saytlaringiz uchta tildan iborat: HTML, CSS va JavaScript.</p>
  <h2>HTML va CSS</h2>
  <p>HTML sahifa mazmunini, CSS esa ko'rinishini belgilaydi. Masalan, <code>&lt;h1&gt;</code> tegi sarlavha yaratadi.</p>
  <blockquote>Yaxshi dizayn — ko'rinmas dizayn: u foydalanuvchiga xalaqit bermaydi.</blockquote>
  <p>Batafsil: <a href="https://developer.mozilla.org">MDN Web Docs</a>.</p>
</article>
```

```solution html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400&family=Nunito:wght@800&display=swap" rel="stylesheet">
<style>
  body {
    font-family: "Inter", Arial, sans-serif;
    font-size: 1.0625rem;
    line-height: 1.7;
    color: #1f2937;
  }
  article {
    max-width: 65ch;
    margin: 0 auto;
    padding: 0 1rem;
  }
  h1, h2 {
    font-family: "Nunito", "Trebuchet MS", sans-serif;
    font-weight: 800;
    line-height: 1.2;
  }
  h1 { font-size: 2.25rem; }
  h2 { font-size: 1.5rem; }
  .lead {
    font-size: 1.25rem;
    color: #6b7280;
  }
  .lead::first-letter {
    font-size: 2.5em;
    font-weight: 800;
    color: #7c3aed;
  }
  blockquote {
    font-style: italic;
    border-left: 5px solid #7c3aed;
    margin: 1.5rem 0;
    padding: 0.5rem 1rem;
    background-color: #f5f3ff;
  }
  code {
    font-family: "Courier New", monospace;
    background-color: #f3f4f6;
    padding: 2px 6px;
    border-radius: 4px;
  }
  a:link { color: #7c3aed; text-decoration: none; }
  a:visited { color: #5b21b6; }
  a:hover { text-decoration: underline; }
  a:active { color: #dc2626; }
</style>
<article>
  <h1>Veb sahifa qanday ishlaydi?</h1>
  <p class="lead">Har kuni ochadigan saytlaringiz uchta tildan iborat: HTML, CSS va JavaScript.</p>
  <h2>HTML va CSS</h2>
  <p>HTML sahifa mazmunini, CSS esa ko'rinishini belgilaydi. Masalan, <code>&lt;h1&gt;</code> tegi sarlavha yaratadi.</p>
  <blockquote>Yaxshi dizayn — ko'rinmas dizayn: u foydalanuvchiga xalaqit bermaydi.</blockquote>
  <p>Batafsil: <a href="https://developer.mozilla.org">MDN Web Docs</a>.</p>
</article>
```
