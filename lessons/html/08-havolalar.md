---
title: Havolalar
part: kontent
summary: a tegi va href; target — yangi oynada ochish; mutlaq va nisbiy manzil; rasm havola; mailto; tugma ko'rinishidagi havola; havola ranglari; sahifa ichidagi xatcho'plar (id va #)
minutes: 30
w3s: html_links html_links_colors html_links_bookmarks
---

Havola (link) — bosilganda boshqa sahifaga, faylga yoki shu sahifaning boshqa joyiga olib boradigan element. Havolalar `<a>` tegi bilan yoziladi.

## Qoidalar

1. Havola: `<a href="manzil">havola matni</a>`. `href` — qayerga olib borishi, teglar orasidagi matn — sahifada ko'rinadigan qismi.
2. `target="_blank"` havolani yangi oyna yoki yorliqda ochadi. Odatda (`_self`) havola shu oynada ochiladi.
3. Boshqa saytga havola — **mutlaq manzil** (`https://...` bilan to'liq). Shu saytdagi sahifaga havola — **nisbiy manzil** (`about.html`).
4. `title` atributi havola haqida qo'shimcha izoh beradi (sichqoncha ustiga borganda chiqadi).
5. Sahifa ichidagi joyga havola: avval elementga `id` beriladi, keyin havolada `href="#id"` yoziladi.
6. Havola matni aniq bo'lsin: «bu yerni bosing» emas, «Dars jadvalini ochish».

## a tegi va href

```html
<p><a href="https://www.w3schools.com/">W3Schools saytiga o'tish</a></p>
<p><a href="https://uz.wikipedia.org" target="_blank">Vikipediya (yangi yorliqda ochiladi)</a></p>
<p><a href="https://www.w3schools.com/html/" title="HTML darsliklari">Sichqonchani ustiga olib boring</a></p>
```

Bu yerda:

* `href` — havola manzili;
* `target="_blank"` — yangi yorliqda ochish;
* `title` — izoh.

Brauzer havolalarni odatda shunday ko'rsatadi:

* bosilmagan havola — ko'k, tagiga chizilgan;
* ochilgan havola — binafsha, tagiga chizilgan;
* bosilayotgan (faol) havola — qizil, tagiga chizilgan.

### target qiymatlari

| Qiymat | Qayerda ochiladi |
|---|---|
| `_self` | Shu oynada (odatiy) |
| `_blank` | Yangi oyna yoki yorliqda |
| `_parent` | Ota freymda |
| `_top` | Butun oynada (freymlardan chiqib) |

## Mutlaq va nisbiy manzil

```htm
<!-- Mutlaq manzil: to'liq, boshqa saytga -->
<a href="https://www.w3schools.com/html/default.asp">HTML darsligi</a>

<!-- Nisbiy manzil: shu saytdagi fayl, https:// siz -->
<a href="about.html">Biz haqimizda</a>
<a href="darslar/html.html">HTML darslari</a>
```

Nisbiy manzil joriy sahifa turgan papkaga nisbatan hisoblanadi. Fayl yo'llari haqida 15-darsda batafsil.

## Rasm, email va tugma havolalar

Havola ichida matn o'rniga rasm bo'lishi mumkin:

```html
<a href="https://uz.wikipedia.org/wiki/Olma">
  <img src="/static/img/frontend/olma.svg" alt="Olma haqida o'qish" width="80" height="80">
</a>
<p>Rasmni bosing — olma haqidagi sahifa ochiladi.</p>
```

`mailto:` havolasi foydalanuvchining pochta dasturini ochib, yangi xat yaratadi:

```html
<a href="mailto:maktab45@example.uz">Bizga xat yozing</a>
```

Havolaga CSS bilan tugma ko'rinishi berish mumkin:

```html
<style>
  a.tugma {
    background-color: #2563eb;
    color: white;
    padding: 10px 20px;
    text-decoration: none;
    border-radius: 6px;
  }
</style>
<p><a class="tugma" href="https://www.w3schools.com/">Darsni boshlash</a></p>
```

* `text-decoration: none` — tagidagi chiziqni olib tashlaydi;
* `padding` — matn atrofida bo'sh joy;
* `border-radius` — burchaklarni yumaloq qiladi.

## Havola ranglari

Havolaning har bir holati uchun alohida rang beriladi. Bular CSS'da **psevdo-klasslar** deyiladi:

| Holat | Qachon |
|---|---|
| `a:link` | Hali ochilmagan havola |
| `a:visited` | Ochilgan havola |
| `a:hover` | Sichqoncha ustida |
| `a:active` | Bosilayotgan payt |

```html
<style>
  a:link    { color: green; text-decoration: none; }
  a:visited { color: purple; }
  a:hover   { color: red; text-decoration: underline; }
  a:active  { color: orange; }
</style>
<p><a href="https://www.w3schools.com/css/" target="_blank">Sichqonchani shu havola ustiga olib boring</a></p>
```

Qoidalar shu tartibda yoziladi: `link`, `visited`, `hover`, `active`. Aks holda ba'zilari ishlamaydi.

## Xatcho'plar: sahifa ichidagi havola

Uzun sahifada kerakli bo'limga tez o'tish uchun:

1. Bo'limga `id` bering: `<h2 id="bob3">3-bob</h2>`.
2. Havolada `#` bilan shu `id` ni yozing: `<a href="#bob3">3-bobga o'tish</a>`.

```html
<p><a href="#bob3">3-bobga o'tish</a></p>
<h2>1-bob</h2>
<p>Birinchi bob matni.</p>
<h2>2-bob</h2>
<p>Ikkinchi bob matni.</p>
<h2 id="bob3">3-bob</h2>
<p>Siz shu yerga o'tdingiz.</p>
```

Boshqa sahifadagi bo'limga ham havola qilish mumkin: `<a href="kitob.html#bob3">`.

## Nima qilish kerak

1. Sahifangizga boshqa saytga havola qo'shing va u yangi yorliqda ochilsin (`target="_blank"`).
2. Saytingizda `about.html` faylini yarating va `index.html` dan unga nisbiy havola qiling.
3. `about.html` dan bosh sahifaga qaytish havolasini qo'shing.
4. Sahifa boshida mundarija yozing: har bir `h2` ga `id` bering va ularga `#` havolalar qo'ying.
5. CSS bilan havola ranglarini o'zgartiring: oddiy, ochilgan va sichqoncha ustidagi holat.

## O'zingizni tekshiring

```quiz
? Havola manzili qaysi atributda yoziladi?
+ `href`
- `src`
- `link`
- `target`

? Havolani yangi yorliqda ochish uchun nima yoziladi?
- `target="_self"`
+ `target="_blank"`
- `target="_new"`
- `open="new"`

? Shu sahifadagi `id="aloqa"` elementiga havola qanday yoziladi?
- `<a href="aloqa">`
+ `<a href="#aloqa">`
- `<a id="#aloqa">`
- `<a href=".aloqa">`

? Qaysi biri nisbiy manzil?
- `https://example.uz/about.html`
+ `about.html`
- `mailto:info@example.uz`
- `https://about.html`

? Sichqoncha havola ustida turgandagi holat qaysi?
- `a:link`
- `a:visited`
+ `a:hover`
- `a:active`

? Havola tagidagi chiziqni olib tashlash uchun?
- `border: none;`
+ `text-decoration: none;`
- `underline: off;`
- `font-style: none;`
```

## Topshiriqlar

### 1. Uchta havola · Oson

Uchta havola yozing: Vikipediya, W3Schools va MDN (`https://developer.mozilla.org`). Hammasi yangi yorliqda ochilsin, har biri alohida paragrafda.

```solution html
<p><a href="https://uz.wikipedia.org" target="_blank">Vikipediya</a></p>
<p><a href="https://www.w3schools.com" target="_blank">W3Schools</a></p>
<p><a href="https://developer.mozilla.org" target="_blank">MDN</a></p>
```

### 2. Rasm havola · Oson

`/static/img/frontend/mushuk.svg` rasmini havola qiling: bosilganda Vikipediyadagi «Mushuk» sahifasi (`https://uz.wikipedia.org/wiki/Mushuk`) yangi yorliqda ochilsin. Rasm kengligi 120.

```solution html
<a href="https://uz.wikipedia.org/wiki/Mushuk" target="_blank">
  <img src="/static/img/frontend/mushuk.svg" alt="Mushuk haqida o'qish" width="120">
</a>
```

### 3. Mundarija · O'rtacha

Uchta bo'limli sahifa yozing: «Kirish», «Asosiy qism», «Xulosa». Sahifa boshida ularga olib boradigan mundarija bo'lsin (xatcho'plar). Har bir bo'lim oxirida «Yuqoriga» havolasi mundarijaga qaytarsin.

```solution html
<h1 id="mundarija">Mundarija</h1>
<p><a href="#kirish">Kirish</a> | <a href="#asosiy">Asosiy qism</a> | <a href="#xulosa">Xulosa</a></p>
<h2 id="kirish">Kirish</h2>
<p>Kirish matni.</p>
<p><a href="#mundarija">Yuqoriga</a></p>
<h2 id="asosiy">Asosiy qism</h2>
<p>Asosiy qism matni.</p>
<p><a href="#mundarija">Yuqoriga</a></p>
<h2 id="xulosa">Xulosa</h2>
<p>Xulosa matni.</p>
<p><a href="#mundarija">Yuqoriga</a></p>
```

### 4. Havola ranglari · O'rtacha

CSS bilan havolalarni sozlang: oddiy holatda to'q ko'k (`#1d4ed8`) va tagida chiziq yo'q; ochilgandan keyin kulrang (`gray`); sichqoncha ustida qizil (`#dc2626`) va tagida chiziq bor. Ikkita havola yozing.

```solution html
<style>
  a:link    { color: #1d4ed8; text-decoration: none; }
  a:visited { color: gray; }
  a:hover   { color: #dc2626; text-decoration: underline; }
</style>
<p><a href="https://www.w3schools.com/html/">HTML darsligi</a></p>
<p><a href="https://www.w3schools.com/css/">CSS darsligi</a></p>
```

### 5. Menyu tugmalari · Qiyin

Sayt menyusini yozing: uchta havola tugma ko'rinishida bitta paragrafda («Bosh sahifa», «Darslar», «Aloqa»):

* tugmalar foni `#0f766e`, matni oq, padding `8px 16px`, burchaklari 4px yumaloq, tagida chiziq yo'q;
* sichqoncha ustida fon `#115e59`;
* «Aloqa» tugmasi `mailto:` havolasi bo'lsin;
* «Darslar» tugmasi sahifa pastidagi `id="darslar"` bo'limiga olib borsin.

```solution html
<style>
  a.tugma {
    background-color: #0f766e;
    color: white;
    padding: 8px 16px;
    border-radius: 4px;
    text-decoration: none;
  }
  a.tugma:hover { background-color: #115e59; }
</style>
<p>
  <a class="tugma" href="#">Bosh sahifa</a>
  <a class="tugma" href="#darslar">Darslar</a>
  <a class="tugma" href="mailto:info@example.uz">Aloqa</a>
</p>
<h2 id="darslar">Darslar</h2>
<p>HTML, CSS va Python darslari.</p>
```
