---
title: Tugmalar va sahifalash (pagination)
part: advanced
summary: Tugma uslubi — rang, o'lcham, padding, burchak, chegara, soya; holatlar — hover, active, focus-visible, disabled; kontur (outline) tugma, ikonka tugma, kenglik bo'yicha tugma; hover effektlari (rang, soya, siljish, fon to'lishi); tugmalar guruhi — gorizontal, vertikal, yopishgan; sahifalash — faol sahifa, hover, chegarali, yumaloq, o'lchamlar, «oldingi/keyingi», breadcrumb
minutes: 30
w3s: css3_buttons css3_buttons_hover css3_buttons_groups css3_pagination css3_pagination_styles
---

Tugma — foydalanuvchi eng ko'p bosadigan element. Yaxshi tugma ko'rinib turadi, bosiladigan ekani tushunarli, sichqoncha kelganda va bosilganda javob beradi, ishlamaydigan holatda esa buni bildiradi. Bu darsda tugma uslublari, ularning holatlari, guruhlari va sahifalar raqamlari (pagination) o'rganiladi.

## Qoidalar

1. Tugma uchun `<button>` (amal bajaradi) yoki `<a>` (boshqa sahifaga olib boradi) ishlatiladi — ikkalasini bir xil ko'rinishga keltirish mumkin.
2. Brauzer standart uslubini almashtirish: `border: none` (yoki o'z chegarangiz), `background`, `color`, `padding`, `border-radius`, `font: inherit`, `cursor: pointer`.
3. Holatlar: `:hover` (ustiga kelganda), `:active` (bosilayotganda), `:focus-visible` (klaviatura fokusi), `:disabled` yoki `[disabled]` (ishlamaydi — `opacity: 0.5; cursor: not-allowed;`).
4. O'lchamlar padding va shrift bilan beriladi: kichik `6px 12px`, oddiy `10px 18px`, katta `14px 28px`. To'liq kenglik — `display: block; width: 100%;`.
5. Tugmalar guruhi: ota-elementga `display: flex`; yopishgan guruhda ichki burchaklar `0`, birinchi va oxirgi tugmalarga alohida yumaloq burchak (`:first-child`, `:last-child`).
6. Sahifalash — havolalar ro'yxati: `display: flex; gap: 4px;`, har havolada padding; joriy sahifa `.faol` class'i (yoki `aria-current="page"`) bilan ajratiladi.
7. Bosiladigan maydon kamida taxminan 40×40px bo'lsin — telefonda barmoq bilan bosish oson bo'ladi.

## Tugma uslublari

```html
<style>
  .btn { display: inline-block; margin: 4px; padding: 10px 18px; border: 2px solid transparent; border-radius: 8px;
         font: 15px Arial; text-decoration: none; cursor: pointer; transition: background-color 0.2s, color 0.2s, border-color 0.2s; }
  .asosiy { background: #2563eb; color: white; }
  .asosiy:hover { background: #1d4ed8; }
  .xavfli { background: #dc2626; color: white; }
  .xavfli:hover { background: #b91c1c; }
  .kontur { background: transparent; color: #2563eb; border-color: #2563eb; }
  .kontur:hover { background: #2563eb; color: white; }
  .oddiy { background: transparent; color: #334155; }
  .oddiy:hover { background: #f1f5f9; }
  .btn:active { transform: translateY(1px); }
  .btn:focus-visible { outline: 3px solid #93c5fd; outline-offset: 2px; }
  .btn:disabled { opacity: 0.5; cursor: not-allowed; }
  .kichik { padding: 5px 10px; font-size: 13px; }
  .katta { padding: 14px 28px; font-size: 18px; }
  .toliq { display: block; width: 100%; box-sizing: border-box; }
</style>
<button class="btn asosiy" type="button">Saqlash</button>
<button class="btn xavfli" type="button">O'chirish</button>
<button class="btn kontur" type="button">Kontur</button>
<button class="btn oddiy" type="button">Bekor qilish</button>
<a class="btn asosiy" href="#">Havola-tugma</a>
<button class="btn asosiy" type="button" disabled>Ishlamaydi</button>
<br>
<button class="btn asosiy kichik" type="button">Kichik</button>
<button class="btn asosiy" type="button">Oddiy</button>
<button class="btn asosiy katta" type="button">Katta</button>
<button class="btn kontur toliq" type="button">To'liq kenglik</button>
```

* `.btn` — umumiy qism, ranglar alohida class'larda: `.asosiy`, `.xavfli`, `.kontur`, `.oddiy` (31-darsdagi «umumiy class'ga yig'ish»);
* hamma tugmada shaffof chegara bor — shuning uchun kontur tugma boshqalardan kattaroq bo'lib qolmaydi;
* `:disabled` — xira va `not-allowed` kursor; `<a>` va `<button>` bir xil ko'rinadi.

## Hover effektlari

```html
<style>
  .h { position: relative; overflow: hidden; margin: 6px; padding: 10px 20px; border: 2px solid #7c3aed; border-radius: 8px; background: white; color: #7c3aed; font: 15px Arial; cursor: pointer; }
  .soya { transition: box-shadow 0.2s, transform 0.2s; }
  .soya:hover { box-shadow: 0 8px 16px rgba(124, 58, 237, 0.35); transform: translateY(-2px); }
  .tolish { z-index: 0; transition: color 0.3s; }
  .tolish::before { content: ""; position: absolute; inset: 0; z-index: -1; background: #7c3aed; transform: scaleX(0); transform-origin: left; transition: transform 0.3s; }
  .tolish:hover { color: white; }
  .tolish:hover::before { transform: scaleX(1); }
  .strelka span { display: inline-block; transition: transform 0.2s; }
  .strelka:hover span { transform: translateX(5px); }
  .bosish { box-shadow: 0 4px 0 #5b21b6; background: #7c3aed; color: white; }
  .bosish:active { box-shadow: none; transform: translateY(4px); }
</style>
<button class="h soya" type="button">Soya</button>
<button class="h tolish" type="button">To'lish</button>
<button class="h strelka" type="button">Davom etish <span>→</span></button>
<button class="h bosish" type="button">Bosish</button>
```

* **soya** — tugma ko'tarilib, ostida rangli soya paydo bo'ladi;
* **to'lish** — `::before` qatlami chapdan o'ngga `scaleX` bilan to'ladi, matn oq bo'ladi (`z-index: -1` — qatlam matn ostida);
* **strelka** — ichidagi strelka o'ngga suriladi: «oldinga» degan ishora;
* **bosish** — haqiqiy tugma kabi pastga «botadi» (36-dars).

## Tugmalar guruhi

```html
<style>
  .guruh { display: inline-flex; margin: 6px 0; }
  .guruh button { padding: 8px 14px; border: 1px solid #cbd5e1; background: white; font: 14px Arial; cursor: pointer; margin-left: -1px; }
  .guruh button:first-child { border-radius: 8px 0 0 8px; margin-left: 0; }
  .guruh button:last-child { border-radius: 0 8px 8px 0; }
  .guruh button:hover { background: #f1f5f9; }
  .guruh .tanlangan { background: #2563eb; border-color: #2563eb; color: white; position: relative; }
  .vert { display: inline-flex; flex-direction: column; width: 160px; }
  .vert button { padding: 8px 12px; border: 1px solid #cbd5e1; background: white; text-align: left; font: 14px Arial; margin-top: -1px; }
  .vert button:first-child { border-radius: 8px 8px 0 0; margin-top: 0; }
  .vert button:last-child { border-radius: 0 0 8px 8px; }
  .alohida { display: flex; gap: 8px; margin: 6px 0; }
  .alohida button { padding: 8px 16px; border: 1px solid #cbd5e1; border-radius: 8px; background: white; font: 14px Arial; cursor: pointer; }
</style>
<div class="guruh" role="group" aria-label="Ko'rinish">
  <button type="button">Kun</button><button class="tanlangan" type="button">Hafta</button><button type="button">Oy</button>
</div>
<br>
<div class="vert" role="group" aria-label="Menyu">
  <button type="button">Profil</button><button type="button">Sozlamalar</button><button type="button">Chiqish</button>
</div>
<div class="alohida"><button type="button">Ha</button><button type="button">Yo'q</button></div>
```

* yopishgan guruh: `margin-left: -1px` — qo'shni chegaralar ustma-ust tushib, 2px emas 1px bo'ladi; faqat chetki burchaklar yumaloq;
* vertikal guruh — `flex-direction: column` va tepa/past burchaklar;
* alohida guruh — oddiy `gap`.

## Sahifalash

```html
<style>
  .sahifa { display: flex; flex-wrap: wrap; gap: 4px; margin: 10px 0; padding: 0; list-style: none; font: 14px Arial; }
  .sahifa a { display: block; min-width: 38px; padding: 8px 10px; box-sizing: border-box; text-align: center; color: #334155; text-decoration: none; border-radius: 6px; transition: background-color 0.2s; }
  .sahifa a:hover { background: #e2e8f0; }
  .sahifa a[aria-current="page"] { background: #2563eb; color: white; }
  .sahifa .ochiq { color: #cbd5e1; pointer-events: none; }
  .chegarali { gap: 0; }
  .chegarali a { border: 1px solid #cbd5e1; border-radius: 0; margin-left: -1px; }
  .chegarali li:first-child a { border-radius: 6px 0 0 6px; }
  .chegarali li:last-child a { border-radius: 0 6px 6px 0; }
  .yumaloq a { border-radius: 50%; padding: 8px 0; width: 38px; }
  .non { display: flex; gap: 6px; padding: 0; list-style: none; font: 14px Arial; color: #64748b; }
  .non li + li::before { content: "/"; margin-right: 6px; color: #cbd5e1; }
  .non a { color: #2563eb; text-decoration: none; }
</style>
<nav aria-label="Sahifalar">
  <ul class="sahifa">
    <li><a class="ochiq" href="#">« Oldingi</a></li>
    <li><a href="#" aria-current="page">1</a></li>
    <li><a href="#">2</a></li>
    <li><a href="#">3</a></li>
    <li><a href="#">4</a></li>
    <li><a href="#">Keyingi »</a></li>
  </ul>
</nav>
<ul class="sahifa chegarali">
  <li><a href="#">«</a></li><li><a href="#">1</a></li><li><a href="#" aria-current="page">2</a></li><li><a href="#">3</a></li><li><a href="#">»</a></li>
</ul>
<ul class="sahifa yumaloq">
  <li><a href="#">1</a></li><li><a href="#">2</a></li><li><a href="#" aria-current="page">3</a></li><li><a href="#">4</a></li>
</ul>
<nav aria-label="Joylashuv">
  <ol class="non"><li><a href="#">Bosh sahifa</a></li><li><a href="#">Darslar</a></li><li>CSS</li></ol>
</nav>
```

* joriy sahifa `aria-current="page"` atributi bilan belgilandi va uslub ham shu atribut bo'yicha (`a[aria-current="page"]`, 25-dars) berildi — ekran o'quvchi ham «joriy sahifa» deb o'qiydi;
* «Oldingi» birinchi sahifada ishlamaydi: och rang va `pointer-events: none`;
* chegarali variant — guruhdagi kabi yopishgan; yumaloq variant — doira tugmalar;
* oxirgisi — «non uvoqlari» (breadcrumb): `li + li::before` bilan oraliqlarga `/` qo'yildi.

## Nima qilish kerak

1. Saytingiz uchun bitta `.btn` asosiy class va 2–4 rang class'i yarating; hamma tugmalar shulardan foydalansin.
2. Har tugmada `:hover`, `:active`, `:focus-visible` va `:disabled` holatlari borligini tekshiring.
3. Kontur va to'ldirilgan tugmalar bir xil o'lchamda bo'lishi uchun hammasiga bir xil qalinlikdagi chegara bering (shaffof bo'lsa ham).
4. Joriy sahifani `aria-current="page"` bilan belgilang.
5. Telefonda tugmalar barmoq bilan bemalol bosiladigan kattalikda ekanini tekshiring.

## O'zingizni tekshiring

```quiz
? Ishlamaydigan tugma uslubi uchun qaysi psevdo-klass?
- `:hover`
- `:checked`
+ `:disabled`
- `:empty`

? Kontur tugma to'ldirilgan tugmadan kattaroq bo'lib qolmasligi uchun?
- Kontur tugmaga `padding: 0`
+ Hamma tugmalarga bir xil qalinlikdagi chegara berish (to'ldirilganlarida shaffof)
- `outline` ishlatish
- `box-sizing: content-box`

? Yopishgan tugmalar guruhida qo'shni chegaralar ikki baravar qalin ko'rinmasligi uchun?
+ `margin-left: -1px;`
- `border: none;`
- `gap: 1px;`
- `border-collapse: collapse;`

? Sahifalashda joriy sahifani belgilashning eng to'g'ri usuli?
- Faqat qizil rang
+ `aria-current="page"` atributi va unga uslub
- `<b>` tegi
- `disabled` atributi

? Tugma klaviatura fokusida ko'rinishi uchun?
- `:active`
- `:target`
+ `:focus-visible`
- `:visited`
```

## Topshiriqlar

### 1. Uch rangli tugmalar · Oson

`.btn` umumiy class (padding 10px 18px, chegarasiz, 6px burchak, oq matn) va uchta rang class'i yarating: `.yashil`, `.sariq` (to'q matn bilan), `.qizil`. Har biri hover'da biroz to'qroq rangga o'tsin.

```solution html
<style>
  .btn { padding: 10px 18px; border: none; border-radius: 6px; color: white; font: 15px Arial; cursor: pointer; transition: background-color 0.2s; }
  .yashil { background: #16a34a; }
  .yashil:hover { background: #15803d; }
  .sariq { background: #facc15; color: #422006; }
  .sariq:hover { background: #eab308; }
  .qizil { background: #dc2626; }
  .qizil:hover { background: #b91c1c; }
</style>
<button class="btn yashil" type="button">Tasdiqlash</button>
<button class="btn sariq" type="button">Ogohlantirish</button>
<button class="btn qizil" type="button">O'chirish</button>
```

### 2. Kapsula kontur tugma · Oson

Kapsula shaklidagi (`border-radius: 999px`) kontur tugma yasang: 2px yashil chegara, yashil matn, shaffof fon; hover'da fon yashil, matn oq bo'lsin; `:focus-visible` da outline.

```solution html
<style>
  .kapsula { padding: 8px 22px; border: 2px solid #16a34a; border-radius: 999px; background: transparent; color: #16a34a; font: 15px Arial; cursor: pointer; transition: background-color 0.2s, color 0.2s; }
  .kapsula:hover { background: #16a34a; color: white; }
  .kapsula:focus-visible { outline: 3px solid #86efac; outline-offset: 2px; }
</style>
<button class="kapsula" type="button">Obuna bo'lish</button>
```

### 3. Segment tanlagich · O'rtacha

«Kunlik», «Haftalik», «Oylik» tugmalaridan iborat yopishgan guruh yasang: tashqi burchaklar 8px, chegaralar ustma-ust (`margin-left: -1px`), tanlangan tugma (`.tanlangan`) to'q ko'k fon va oq matnli.

```solution html
<style>
  .seg { display: inline-flex; }
  .seg button { padding: 8px 16px; border: 1px solid #94a3b8; background: white; font: 14px Arial; margin-left: -1px; cursor: pointer; }
  .seg button:first-child { margin-left: 0; border-radius: 8px 0 0 8px; }
  .seg button:last-child { border-radius: 0 8px 8px 0; }
  .seg .tanlangan { background: #1e40af; border-color: #1e40af; color: white; position: relative; }
</style>
<div class="seg" role="group" aria-label="Davr">
  <button type="button">Kunlik</button><button class="tanlangan" type="button">Haftalik</button><button type="button">Oylik</button>
</div>
```

### 4. Sahifalash · O'rtacha

1 dan 5 gacha sahifa raqamlari, «‹» va «›» bilan sahifalash yasang: flex, har havola 36×36px markazlangan, hover'da kulrang fon, joriy sahifa (3) `aria-current="page"` bilan yashil fonda, 50% yumaloq.

```solution html
<style>
  .sahifa { display: flex; gap: 6px; padding: 0; list-style: none; font: 14px Arial; }
  .sahifa a { display: flex; align-items: center; justify-content: center; width: 36px; height: 36px; border-radius: 50%; color: #334155; text-decoration: none; }
  .sahifa a:hover { background: #e2e8f0; }
  .sahifa a[aria-current="page"] { background: #16a34a; color: white; }
</style>
<nav aria-label="Sahifalar">
  <ul class="sahifa">
    <li><a href="#" aria-label="Oldingi">‹</a></li>
    <li><a href="#">1</a></li>
    <li><a href="#">2</a></li>
    <li><a href="#" aria-current="page">3</a></li>
    <li><a href="#">4</a></li>
    <li><a href="#">5</a></li>
    <li><a href="#" aria-label="Keyingi">›</a></li>
  </ul>
</nav>
```

### 5. Tugmalar tizimi · Qiyin

To'liq tugmalar tizimi yasang: `.btn` (asos, shaffof 2px chegara, `:focus-visible`, `:disabled`, `:active` da 1px pastga), ranglar `.asosiy` va `.kontur`, o'lchamlar `.kichik` va `.katta`, ichida ikonkali tugma (emoji va matn orasida 8px — `display: inline-flex; gap: 8px; align-items: center`) va hover'da chapdan to'ladigan `.tolish` tugma (`::before` va `scaleX`). Hammasini bir sahifada namuna sifatida ko'rsating.

```solution html
<style>
  .btn { display: inline-flex; align-items: center; gap: 8px; margin: 4px; padding: 10px 18px; border: 2px solid transparent; border-radius: 8px; font: 15px Arial; cursor: pointer; text-decoration: none; transition: background-color 0.2s, color 0.2s; }
  .btn:active { transform: translateY(1px); }
  .btn:focus-visible { outline: 3px solid #a5b4fc; outline-offset: 2px; }
  .btn:disabled { opacity: 0.5; cursor: not-allowed; }
  .asosiy { background: #4f46e5; color: white; }
  .asosiy:hover { background: #4338ca; }
  .kontur { background: transparent; color: #4f46e5; border-color: #4f46e5; }
  .kontur:hover { background: #eef2ff; }
  .kichik { padding: 5px 10px; font-size: 13px; }
  .katta { padding: 14px 28px; font-size: 18px; }
  .tolish { position: relative; overflow: hidden; z-index: 0; background: white; color: #4f46e5; border-color: #4f46e5; transition: color 0.3s; }
  .tolish::before { content: ""; position: absolute; inset: 0; z-index: -1; background: #4f46e5; transform: scaleX(0); transform-origin: left; transition: transform 0.3s; }
  .tolish:hover { color: white; }
  .tolish:hover::before { transform: scaleX(1); }
</style>
<div>
  <button class="btn asosiy kichik" type="button">Kichik</button>
  <button class="btn asosiy" type="button">Oddiy</button>
  <button class="btn asosiy katta" type="button">Katta</button>
</div>
<div>
  <button class="btn kontur" type="button">Kontur</button>
  <button class="btn asosiy" type="button"><span aria-hidden="true">💾</span>Saqlash</button>
  <button class="btn tolish" type="button">To'lish effekti</button>
  <button class="btn asosiy" type="button" disabled>O'chiq</button>
</div>
```
