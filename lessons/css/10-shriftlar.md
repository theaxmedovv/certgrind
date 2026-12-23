---
title: CSS shriftlar — oila, uslub, o'lcham, Google Fonts va qisqa yozuv
part: matn
summary: font-family va shrift oilalari (serif, sans-serif, monospace, cursive, fantasy); xavfsiz shriftlar va zaxira shriftlar; font-style, font-weight, font-variant; font-size (px, em, rem, vw); Google Fonts ulash; shriftlarni juftlash; font qisqa yozuvi
minutes: 30
w3s: css_font css_font_websafe css_font_fallbacks css_font_style css_font_size css_font_google css_font_pairings css_font_shorthand
---

Shrift — harflarning chizilish uslubi. To'g'ri tanlangan shrift matnni o'qishga qulay qiladi va saytga o'z «ovozini» beradi. CSS'da shrift oilasi, qalinligi, qiyaligi va o'lchami alohida xususiyatlar bilan beriladi.

## Qoidalar

1. `font-family` — shrift nomi. Bir nechta nom vergul bilan yoziladi: birinchisi topilmasa, keyingisi olinadi. Ro'yxat oxirida doim umumiy oila turadi (`serif`, `sans-serif`, `monospace`, `cursive`, `fantasy`).
2. Nomida probel bor shrift qo'shtirnoqda yoziladi: `"Times New Roman"`.
3. `font-style` — `normal`, `italic` (kursiv), `oblique` (qiya).
4. `font-weight` — qalinlik: `normal` (400), `bold` (700) yoki 100–900 oralig'idagi son.
5. `font-size` — o'lcham. `px` — qat'iy, `em` — ota-element shriftiga nisbatan, `rem` — `html` elementi shriftiga nisbatan, `vw` — oyna kengligiga nisbatan.
6. Brauzerda standart shrift o'lchami 16px: `1em` = `1rem` = 16px (agar o'zgartirilmagan bo'lsa).
7. Qisqa yozuv `font: italic bold 18px/1.5 Arial, sans-serif;` — tartib: uslub, variant, qalinlik, o'lcham/qator balandligi, oila. **O'lcham va oila majburiy**.

## Shrift oilalari

```html
<style>
  p { font-size: 20px; margin: 6px 0; }
</style>
<p style="font-family: serif;">serif — harflar uchida kichik «oyoqchalar» bor</p>
<p style="font-family: sans-serif;">sans-serif — oyoqchasiz, ekranda toza ko'rinadi</p>
<p style="font-family: monospace;">monospace — hamma harf bir xil eni: iii va WWW</p>
<p style="font-family: cursive;">cursive — qo'lyozmaga o'xshash</p>
<p style="font-family: fantasy;">fantasy — bezakli</p>
```

* **serif** (Times New Roman, Georgia) — kitob va gazetalarda ko'p;
* **sans-serif** (Arial, Verdana, Helvetica) — ekranda o'qish oson, saytlarda eng ko'p ishlatiladi;
* **monospace** (Courier New, Consolas) — dastur kodi uchun;
* `cursive` va `fantasy` faqat sarlavha yoki bezak uchun — uzun matnni o'qish qiyin.

### Xavfsiz va zaxira shriftlar

Brauzer faqat kompyuterda o'rnatilgan shriftni ko'rsata oladi. Deyarli hamma joyda bor shriftlar **xavfsiz shriftlar** deyiladi: Arial, Verdana, Tahoma, Trebuchet MS, Times New Roman, Georgia, Garamond, Courier New.

```html
<style>
  .a { font-family: "Bunday Shrift Yoq", Verdana, sans-serif; }
  .b { font-family: Georgia, "Times New Roman", serif; }
  .c { font-family: "Courier New", Consolas, monospace; }
</style>
<p class="a">Birinchi shrift topilmadi — Verdana olindi</p>
<p class="b">Georgia, bo'lmasa Times New Roman, bo'lmasa istalgan serif</p>
<p class="c">Kod uchun: Courier New → Consolas → monospace</p>
```

Brauzer ro'yxatni chapdan o'ngga tekshiradi va birinchi topilgan shriftni oladi. Oxiridagi umumiy oila — kafolat: hech biri topilmasa ham matn shu turdagi biror shriftda chiqadi.

## Uslub, qalinlik va variant

```html
<style>
  p { font-family: Arial, sans-serif; font-size: 18px; margin: 4px 0; }
</style>
<p style="font-style: italic;">font-style: italic</p>
<p style="font-weight: 300;">font-weight: 300 — ingichka</p>
<p style="font-weight: normal;">font-weight: normal (400)</p>
<p style="font-weight: bold;">font-weight: bold (700)</p>
<p style="font-weight: 900;">font-weight: 900 — eng qalin</p>
<p style="font-variant: small-caps;">font-variant: small-caps — Kichik Bosh Harflar</p>
```

Shriftda shu qalinlik bo'lmasa, brauzer eng yaqinini oladi — shuning uchun ba'zi shriftlarda 300 va 400 bir xil ko'rinishi mumkin.

## Shrift o'lchami

```html
<style>
  .ota { font-size: 20px; border: 1px dashed #94a3b8; padding: 6px; }
</style>
<p style="font-size: 12px;">12px</p>
<p style="font-size: 24px;">24px</p>
<p style="font-size: 1.5rem;">1.5rem = 24px (html shrifti 16px bo'lsa)</p>
<div class="ota">
  Ota-element 20px.
  <p style="font-size: 1.5em;">1.5em = 30px — ota-elementga nisbatan</p>
  <p style="font-size: 1.5rem;">1.5rem = 24px — ota-elementga qaramaydi</p>
</div>
<p style="font-size: 5vw;">5vw — oyna kengligining 5%</p>
```

* `em` ichma-ich qo'yilganda ko'payib boradi: 1.5em ichida yana 1.5em = 2.25 baravar. `rem` esa doim bitta asosga tayanadi — shuning uchun `rem` bilan ishlash osonroq;
* `vw` bilan yozilgan matn oyna kengayganda kattalashadi, torayganda kichrayadi (natija oynasini o'zgartirib ko'ring);
* sarlavhalarning (`h1`–`h6`) standart o'lchamlari bor, lekin muhim matnni faqat kattaroq qilish uchun sarlavha teglaridan foydalanmang — `font-size` ishlating.

## Google Fonts

Google Fonts — bepul shriftlar to'plami. Shrift `<head>` ichiga `<link>` bilan ulanadi, keyin `font-family` da nomi yoziladi:

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lobster&family=Nunito:wght@400;700&display=swap">
<style>
  h2 { font-family: "Lobster", cursive; font-size: 34px; margin: 0; color: #be123c; }
  p { font-family: "Nunito", sans-serif; font-size: 17px; }
</style>
<h2>Lobster — sarlavha uchun</h2>
<p>Nunito — oddiy matn uchun. <strong>Qalin varianti ham (700) ulangan.</strong></p>
```

* `family=Lobster` — bitta shrift; `&family=...` bilan bir nechtasi bir so'rovda ulanadi;
* `wght@400;700` — faqat kerakli qalinliklar yuklanadi (ortiqcha yuklash sahifani sekinlashtiradi);
* `display=swap` — shrift yuklanguncha matn oddiy shriftda ko'rinib turadi;
* zaxira oilani (`cursive`, `sans-serif`) baribir yozing — internet bo'lmasa shu ishlatiladi.

### Shriftlarni juftlash

Odatda sarlavha uchun bitta, matn uchun boshqa shrift tanlanadi. Qoidalar: ikkitadan ortiq shrift ishlatmang; bir-biridan aniq farq qiladigan, lekin «urishmaydigan» juftlarni tanlang (masalan, serif sarlavha + sans-serif matn).

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Merriweather:wght@700&family=Open+Sans&display=swap">
<style>
  h2 { font-family: "Merriweather", Georgia, serif; margin-bottom: 4px; }
  p { font-family: "Open Sans", Arial, sans-serif; line-height: 1.6; margin-top: 0; }
</style>
<h2>Merriweather + Open Sans</h2>
<p>Klassik juftlik: sarlavha serif shriftda jiddiy ko'rinadi, matn esa sans-serif shriftda oson o'qiladi.</p>
```

## Qisqa yozuv

```css
p {
  font-style: italic;
  font-weight: bold;
  font-size: 18px;
  line-height: 1.5;
  font-family: Georgia, serif;
}
/* aynan shu: */
p { font: italic bold 18px/1.5 Georgia, serif; }
```

```html
<p style="font: 20px Arial, sans-serif;">font: 20px Arial — faqat majburiy qismlar</p>
<p style="font: italic 700 16px/2 Georgia, serif;">italic 700 16px/2 Georgia — qator balandligi 2</p>
<p style="font: bold Arial;">Bu qoida ishlamaydi — o'lcham yo'q, shuning uchun butun qator e'tiborsiz qoldi</p>
```

Oxirgi paragrafda o'lcham yo'q — qisqa yozuv noto'g'ri, brauzer uni butunlay tashlab yubordi va matn oddiy shriftda chiqdi.

## Nima qilish kerak

1. Saytingiz uchun bitta asosiy shrift tanlang va uni `body` ga bering: `body { font-family: Arial, sans-serif; }`.
2. Har `font-family` ro'yxati oxiriga umumiy oilani yozing.
3. Shrift o'lchamlarini `rem` bilan bering — foydalanuvchi brauzerda shriftni kattalashtirsa, sayt ham moslashadi.
4. Google Fonts'dan ko'pi bilan ikkita shrift va faqat kerakli qalinliklarni ulang.
5. Uzun matn uchun o'lchamni 16px dan kichik qilmang.

## O'zingizni tekshiring

```quiz
? `font-family: "Open Sans", Arial, sans-serif;` da Open Sans topilmasa nima bo'ladi?
- Matn ko'rinmaydi
+ Arial ishlatiladi
- Darhol sans-serif ishlatiladi
- Brauzer xato beradi

? Ekranda o'qish uchun eng ko'p tavsiya qilinadigan oila?
- cursive
- fantasy
+ sans-serif
- monospace

? Ota-element shrifti 20px. Ichidagi `font-size: 2em;` necha piksel?
- 16px
- 32px
+ 40px
- 20px

? `html` shrifti 16px, ota-element 20px. Ichidagi `font-size: 2rem;`?
+ 32px
- 40px
- 36px
- 20px

? `font-weight: 700` nimaga teng?
- normal
+ bold
- lighter
- italic

? Qaysi qisqa yozuv to'g'ri?
- `font: bold Arial;`
- `font: 16px;`
+ `font: italic 16px Arial, sans-serif;`
- `font: Arial 16px bold;`
> Qisqa yozuvda o'lcham va oila majburiy, oila oxirida turadi.
```

## Topshiriqlar

### 1. Uch oila · Oson

Uchta paragraf yozing: birinchisi Georgia (zaxirasi serif), ikkinchisi Verdana (zaxirasi sans-serif), uchinchisi Courier New (zaxirasi monospace). Hammasining o'lchami 18px.

```solution html
<style>
  p { font-size: 18px; }
</style>
<p style="font-family: Georgia, serif;">Georgia</p>
<p style="font-family: Verdana, sans-serif;">Verdana</p>
<p style="font-family: 'Courier New', monospace;">Courier New</p>
```

### 2. Qalinlik zinapoyasi · Oson

Arial shriftida «Salom» so'zini besh marta yozing, qalinliklari 100, 300, 400, 700 va 900, har biri alohida qatorda, o'lchami 22px.

```solution html
<style>
  p { font-family: Arial, sans-serif; font-size: 22px; margin: 2px 0; }
</style>
<p style="font-weight: 100;">Salom 100</p>
<p style="font-weight: 300;">Salom 300</p>
<p style="font-weight: 400;">Salom 400</p>
<p style="font-weight: 700;">Salom 700</p>
<p style="font-weight: 900;">Salom 900</p>
```

### 3. rem bilan sarlavhalar · O'rtacha

`html` shriftini 16px qiling. `h1` — 2.5rem, `h2` — 1.75rem, `p` — 1rem, `small` — 0.8rem bo'lsin. Har biriga misol matn yozing va yonida piksel qiymatini qavsda ko'rsating.

```solution html
<style>
  html { font-size: 16px; }
  h1 { font-size: 2.5rem; }
  h2 { font-size: 1.75rem; }
  p { font-size: 1rem; }
  small { font-size: 0.8rem; }
</style>
<h1>Sarlavha (40px)</h1>
<h2>Kichik sarlavha (28px)</h2>
<p>Oddiy matn (16px)</p>
<small>Izoh (12.8px)</small>
```

### 4. Google shrifti · O'rtacha

Google Fonts'dan «Pacifico» shriftini ulang va uni sarlavhaga bering (zaxirasi cursive), oddiy matnga esa «Roboto» (zaxirasi Arial, sans-serif). Sarlavha 36px, rangi `#0e7490`.

```solution html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Pacifico&family=Roboto&display=swap">
<style>
  h1 { font-family: "Pacifico", cursive; font-size: 36px; color: #0e7490; }
  p { font-family: "Roboto", Arial, sans-serif; }
</style>
<h1>Dengiz bo'yida</h1>
<p>Sarlavha Pacifico, matn Roboto shriftida.</p>
```

### 5. Qisqa yozuvli matn mavzusi · Qiyin

Kichik blog sahifasi uchun shrift qoidalarini faqat `font` qisqa yozuvi bilan yozing: `body` — 16px, qator balandligi 1.6, Arial/sans-serif; `h1` — qalin 32px, qator balandligi 1.2, Georgia/serif; `.izoh` — kursiv 14px Arial/sans-serif; `code` — 15px "Courier New"/monospace.

```solution html
<style>
  body { font: 16px/1.6 Arial, sans-serif; }
  h1 { font: bold 32px/1.2 Georgia, serif; }
  .izoh { font: italic 14px Arial, sans-serif; color: #64748b; }
  code { font: 15px "Courier New", monospace; background: #f1f5f9; padding: 1px 4px; }
</style>
<h1>CSS shriftlari</h1>
<p>Matn shriftini <code>font</code> qisqa yozuvi bilan berish mumkin.</p>
<p class="izoh">Muallif: 7-A sinf o'quvchisi</p>
```
