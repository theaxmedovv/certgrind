---
title: CSS o'zgaruvchilari (custom properties) va @property
part: advanced
summary: O'zgaruvchi e'lon qilish (--nom) va var() bilan ishlatish; :root — global o'zgaruvchilar; zaxira qiymat var(--x, qiymat); meros va qayta belgilash (lokal o'zgaruvchi); mavzular (yorug' va qorong'i); media query ichida o'zgaruvchini o'zgartirish; JavaScript bilan o'qish va yozish (faqat kod sifatida); @property — turi, boshlang'ich qiymati va animatsiya
minutes: 30
w3s: css3_variables css3_variables_overriding css3_variables_javascript css3_variables_mediaqueries css3_property
---

Saytda bir xil rang o'nlab joyda takrorlanadi: tugmalar, havolalar, chegaralar, sarlavhalar. Rangni o'zgartirmoqchi bo'lsangiz, hamma joyni qidirib topishingiz kerak. CSS o'zgaruvchilari bu muammoni hal qiladi: qiymat **bir marta** e'lon qilinadi va hamma joyda nomi bilan ishlatiladi. Uni o'zgartirsangiz, butun sayt birdaniga o'zgaradi.

## Qoidalar

1. O'zgaruvchi ikki chiziqcha bilan boshlanadi: `--asosiy-rang: #2563eb;`. Nomda katta-kichik harf farqlanadi (`--rang` va `--Rang` — har xil).
2. Ishlatish: `color: var(--asosiy-rang);`. O'zgaruvchi faqat xususiyat **qiymati** o'rnida ishlatiladi, xususiyat nomi yoki selektor o'rnida emas.
3. `:root { ... }` ichida e'lon qilingan o'zgaruvchilar global — butun sahifada ishlaydi. Boshqa selektor ichida e'lon qilinsa — faqat shu element va uning bolalarida.
4. Zaxira qiymat: `var(--rang, #333)` — o'zgaruvchi topilmasa `#333` ishlatiladi.
5. O'zgaruvchilar meros qilinadi va qayta belgilanadi: `.xavfli { --asosiy-rang: #dc2626; }` — faqat shu element ichida rang boshqacha bo'ladi (kaskad va meros — 29-dars).
6. Media query ichida o'zgaruvchi qiymatini o'zgartirish mumkin: `@media (max-width: 600px) { :root { --boshliq: 20px; } }`.
7. `@property --nom { syntax: "<color>"; inherits: false; initial-value: red; }` — o'zgaruvchiga tur beradi. Turi ma'lum bo'lgan o'zgaruvchini brauzer **animatsiya** qila oladi (masalan, gradient ranglari yoki burchagini).

## E'lon qilish va ishlatish

```html
<style>
  :root {
    --asosiy: #2563eb;
    --asosiy-toq: #1e40af;
    --fon: #f8fafc;
    --radius: 10px;
    --oraliq: 16px;
  }
  .karta { background: var(--fon); border: 2px solid var(--asosiy); border-radius: var(--radius); padding: var(--oraliq); font-family: Arial; margin-bottom: var(--oraliq); }
  .karta h3 { margin-top: 0; color: var(--asosiy-toq); }
  .tugma { background: var(--asosiy); color: white; border: none; border-radius: var(--radius); padding: 8px var(--oraliq); }
  .zaxira { color: var(--yoq-ozgaruvchi, #16a34a); font-family: Arial; }
</style>
<div class="karta">
  <h3>O'zgaruvchilar</h3>
  <p>Rang, burchak va oraliqlar bitta joyda — :root ichida.</p>
  <button class="tugma" type="button">Tugma</button>
</div>
<p class="zaxira">--yoq-ozgaruvchi e'lon qilinmagan, shuning uchun zaxira rang (yashil) ishlatildi.</p>
```

* `:root` — sahifaning ildiz elementi (`html`); undagi o'zgaruvchilar hamma joyda ko'rinadi;
* `--asosiy` ni `:root` da bitta joyda o'zgartirsangiz, chegara va tugma rangi birga o'zgaradi;
* `var(--oraliq)` padding ichida boshqa qiymat bilan birga ham ishlatildi: `8px var(--oraliq)`.

## Qayta belgilash — lokal o'zgaruvchilar

```html
<style>
  :root { --rang: #2563eb; }
  .btn { --rang-fon: var(--rang); background: var(--rang-fon); color: white; border: none; border-radius: 8px; padding: 9px 16px; margin: 4px; font: 14px Arial; }
  .btn:hover { --rang-fon: #0f172a; }
  .yashil { --rang: #16a34a; }
  .qizil { --rang: #dc2626; }
  .yashil .btn, .qizil .btn { --rang-fon: var(--rang); }
  .bolim { padding: 8px; margin: 6px 0; border-left: 4px solid var(--rang); font-family: Arial; }
</style>
<div class="bolim"><button class="btn" type="button">Standart (ko'k)</button></div>
<div class="bolim yashil"><button class="btn" type="button">Yashil bo'lim ichida</button></div>
<div class="bolim qizil"><button class="btn" type="button">Qizil bo'lim ichida</button></div>
```

* `.yashil` va `.qizil` ichida `--rang` qayta belgilandi — shu bo'lim ichidagi chegara va tugmalar o'z rangini oldi;
* bitta `.btn` class'i uch xil ko'rinishda: alohida `.btn-yashil`, `.btn-qizil` class'lari kerak emas;
* hover'da faqat `--rang-fon` o'zgartirildi — `background` qoidasini qayta yozish shart bo'lmadi.

## Mavzular va media query

```html
<style>
  .mavzu { --fon: #ffffff; --matn: #0f172a; --chegara: #e2e8f0; --urgu: #2563eb;
           background: var(--fon); color: var(--matn); border: 1px solid var(--chegara); border-radius: 10px; padding: 14px; margin-bottom: 8px; font-family: Arial; }
  .mavzu.qorongi { --fon: #0f172a; --matn: #e2e8f0; --chegara: #334155; --urgu: #60a5fa; }
  .mavzu a { color: var(--urgu); }
  .moslashuv { --sarlavha: 28px; --ichki: 20px; padding: var(--ichki); background: #fef3c7; font-family: Arial; }
  .moslashuv h2 { margin: 0; font-size: var(--sarlavha); }
  @media (max-width: 500px) { .moslashuv { --sarlavha: 20px; --ichki: 10px; } }
</style>
<div class="mavzu"><b>Yorug' mavzu.</b> <a href="#">Havola</a></div>
<div class="mavzu qorongi"><b>Qorong'i mavzu.</b> <a href="#">Havola</a></div>
<div class="moslashuv"><h2>Natija oynasini 500px dan toraytiring</h2></div>
```

* ikkala blok bir xil qoidalardan foydalanadi, faqat `.qorongi` class'i o'zgaruvchilar qiymatini almashtiradi — mavzu almashishi uchun bitta class yetarli;
* media query ichida faqat o'zgaruvchilar qayta belgilandi — `font-size` va `padding` qoidalarini takrorlash shart bo'lmadi.

Tizimdagi qorong'i rejimga avtomatik moslashish uchun: `@media (prefers-color-scheme: dark) { :root { --fon: #0f172a; --matn: #e2e8f0; } }`.

### JavaScript bilan

O'zgaruvchilarni JavaScript orqali o'qish va o'zgartirish mumkin. Darsdagi natija oynasida skriptlar ishlamaydi, shuning uchun kodni faqat ko'rib chiqamiz:

```css
/* CSS */
:root { --asosiy: #2563eb; }

/* JavaScript (alohida .js faylda yoki <script> ichida):
   const ildiz = document.documentElement;
   // o'qish:
   getComputedStyle(ildiz).getPropertyValue("--asosiy");   // "#2563eb"
   // o'zgartirish — butun sayt rangi birdaniga o'zgaradi:
   ildiz.style.setProperty("--asosiy", "#dc2626");
*/
```

Masalan, «Mavzu» tugmasi bosilganda JavaScript `body` ga `qorongi` class'ini qo'shadi yoki o'zgaruvchini `setProperty` bilan o'zgartiradi — qolganini CSS o'zi bajaradi.

## @property — turli o'zgaruvchi

Oddiy o'zgaruvchini brauzer shunchaki matn deb biladi, shuning uchun uni silliq o'zgartira olmaydi. `@property` bilan turini aytsak, animatsiya mumkin bo'ladi:

```html
<style>
  @property --burchak { syntax: "<angle>"; inherits: false; initial-value: 0deg; }
  @property --rang1 { syntax: "<color>"; inherits: false; initial-value: #f97316; }
  .halqa { width: 130px; height: 130px; border-radius: 50%; display: inline-block; margin: 10px;
           background: conic-gradient(from var(--burchak), #2563eb, #db2777, #facc15, #2563eb);
           animation: ayla 4s linear infinite; }
  @keyframes ayla { to { --burchak: 360deg; } }
  .tugma { padding: 12px 24px; border: none; border-radius: 10px; color: white; font: bold 16px Arial; margin: 10px; vertical-align: middle;
           background: linear-gradient(90deg, var(--rang1), #db2777); transition: --rang1 0.6s; }
  .tugma:hover { --rang1: #2563eb; }
</style>
<div class="halqa"></div>
<button class="tugma" type="button">Ustiga keling</button>
```

* `syntax: "<angle>"` — `--burchak` burchak ekanini bildiradi; shuning uchun `@keyframes` uni 0 dan 360 darajagacha silliq o'zgartiradi va gradient aylanadi;
* `--rang1` — rang turidagi o'zgaruvchi: gradientning bir rangi hover'da silliq o'zgaradi. Oddiy `background` gradientini `transition` bilan silliq o'zgartirib bo'lmaydi, `@property` bilan esa bo'ladi;
* boshqa turlar: `<length>`, `<number>`, `<percentage>`, `<length-percentage>`, `*` (istalgan).

## Nima qilish kerak

1. Saytingizning asosiy ranglari, shrift o'lchamlari, burchak va oraliqlarini `:root` da o'zgaruvchi qilib yozing.
2. O'zgaruvchilarga ma'noli nom bering: `--qizil` emas, `--xato-rangi`; `--16px` emas, `--oraliq-orta`.
3. Komponent variantlarini (rangli tugmalar, bo'limlar) lokal o'zgaruvchilar bilan yasang.
4. Qorong'i mavzuni o'zgaruvchilar orqali qo'shing — bitta class yoki media query bilan.
5. Gradient yoki burchakni animatsiya qilish kerak bo'lsa, `@property` ishlating.

## O'zingizni tekshiring

```quiz
? CSS o'zgaruvchisi qanday e'lon qilinadi?
- `$rang: red;`
- `@rang: red;`
+ `--rang: red;`
- `var rang = red;`

? Global o'zgaruvchilar odatda qayerda e'lon qilinadi?
- `body` ichida
+ `:root` ichida
- `@media` ichida
- `*` ichida

? `color: var(--matn, black);` — `--matn` e'lon qilinmagan bo'lsa?
- Rang shaffof bo'ladi
+ `black` ishlatiladi
- Xato chiqadi
- Rang meros qilinmaydi

? `.karta { --rang: green; }` yozilsa, `--rang` qayerda yashil bo'ladi?
- Butun sahifada
+ `.karta` elementi va uning ichidagi elementlarda
- Faqat `.karta` ning o'zida, bolalarida emas
- Hech qayerda

? Gradient rangini `transition` bilan silliq o'zgartirish uchun nima kerak?
- `transition: background 1s;` ning o'zi yetarli
+ Rangni `@property` bilan turli o'zgaruvchi qilib e'lon qilish
- `!important`
- `will-change: gradient;`
```

## Topshiriqlar

### 1. Rang palitrasi · Oson

`:root` da uchta o'zgaruvchi e'lon qiling: `--asosiy`, `--ikkinchi`, `--matn`. Ularni sarlavha rangi, tugma foni va paragraf rangida ishlating.

```solution html
<style>
  :root { --asosiy: #7c3aed; --ikkinchi: #f97316; --matn: #334155; }
  h1 { color: var(--asosiy); }
  p { color: var(--matn); }
  button { background: var(--ikkinchi); color: white; border: none; border-radius: 6px; padding: 8px 16px; }
</style>
<h1>Mening saytim</h1>
<p>Ranglar o'zgaruvchilarda saqlanadi.</p>
<button type="button">Bosing</button>
```

### 2. Zaxira qiymat · Oson

Ikkita paragraf yozing: birinchisi `var(--rang, #dc2626)` bilan (o'zgaruvchi yo'q — qizil bo'ladi), ikkinchisida `style="--rang: #16a34a"` bilan o'zgaruvchi berilgan va u yashil bo'ladi. Ikkalasi ham bitta `.p` class'idan foydalansin.

```solution html
<style>
  .p { color: var(--rang, #dc2626); font: 16px Arial; }
</style>
<p class="p">O'zgaruvchi yo'q — zaxira rang (qizil)</p>
<p class="p" style="--rang: #16a34a;">O'zgaruvchi berilgan — yashil</p>
```

### 3. Rangli ogohlantirishlar · O'rtacha

Bitta `.xabar` class'i (fon `var(--och)`, chap chegara 4px `var(--toq)`, matn `var(--toq)`) va uchta variant: `.ok`, `.ogoh`, `.xato` — ular faqat `--och` va `--toq` o'zgaruvchilarini qayta belgilaydi.

```solution html
<style>
  .xabar { --och: #f1f5f9; --toq: #334155; background: var(--och); border-left: 4px solid var(--toq); color: var(--toq); padding: 10px 14px; margin-bottom: 8px; font: 14px Arial; }
  .ok { --och: #dcfce7; --toq: #166534; }
  .ogoh { --och: #fef9c3; --toq: #854d0e; }
  .xato { --och: #fee2e2; --toq: #991b1b; }
</style>
<div class="xabar ok">Muvaffaqiyatli saqlandi</div>
<div class="xabar ogoh">Diqqat: muddat tugayapti</div>
<div class="xabar xato">Xato: maydon to'ldirilmagan</div>
```

### 4. Moslashuvchan o'lchamlar · O'rtacha

`:root` da `--sarlavha: 32px` va `--oraliq: 24px` e'lon qiling va ularni `h1` va `.bolim` padding'ida ishlating. 600px dan tor ekranda media query ichida faqat o'zgaruvchilarni `22px` va `12px` ga o'zgartiring.

```solution html
<style>
  :root { --sarlavha: 32px; --oraliq: 24px; }
  h1 { font-size: var(--sarlavha); margin: 0 0 8px; }
  .bolim { padding: var(--oraliq); background: #e0f2fe; border-radius: 10px; font-family: Arial; }
  @media (max-width: 600px) { :root { --sarlavha: 22px; --oraliq: 12px; } }
</style>
<div class="bolim">
  <h1>Moslashuvchan sarlavha</h1>
  <p>Oyna torayganda sarlavha va oraliqlar kichrayadi.</p>
</div>
```

### 5. Mavzuli karta va aylanuvchi chegara · Qiyin

Ikki karta yasang: yorug' va qorong'i (`.qorongi` class'i faqat o'zgaruvchilarni almashtiradi: `--fon`, `--matn`, `--urgu`). Har kartaning atrofida `@property --b` (`<angle>`) yordamida aylanib turadigan konusli gradient chegara bo'lsin: karta `border: 3px solid transparent`, fon ikki qatlam — ichki `linear-gradient(var(--fon), var(--fon)) padding-box` va tashqi `conic-gradient(from var(--b), var(--urgu), transparent, var(--urgu)) border-box`; `@keyframes` bilan `--b` 0deg dan 360deg gacha 3s da cheksiz o'zgarsin.

```solution html
<style>
  @property --b { syntax: "<angle>"; inherits: false; initial-value: 0deg; }
  @keyframes aylan { to { --b: 360deg; } }
  .karta {
    --fon: #ffffff; --matn: #0f172a; --urgu: #2563eb;
    display: inline-block; width: 200px; margin: 8px; padding: 16px; border-radius: 12px; font-family: Arial; color: var(--matn);
    border: 3px solid transparent;
    background: linear-gradient(var(--fon), var(--fon)) padding-box,
                conic-gradient(from var(--b), var(--urgu), transparent, var(--urgu)) border-box;
    animation: aylan 3s linear infinite;
  }
  .karta.qorongi { --fon: #0f172a; --matn: #e2e8f0; --urgu: #f472b6; }
  .karta h3 { margin-top: 0; color: var(--urgu); }
</style>
<div class="karta"><h3>Yorug'</h3><p>Chegara aylanib turadi.</p></div>
<div class="karta qorongi"><h3>Qorong'i</h3><p>Faqat o'zgaruvchilar boshqa.</p></div>
```
