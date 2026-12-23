---
title: CSS ikonkalar — Font Awesome, Bootstrap Icons va Google ikonkalari
part: matn
summary: Ikonka kutubxonasini <link> bilan ulash; Font Awesome (fa-solid, fa-regular, fa-brands); Bootstrap Icons (bi-…); Google Material Icons; ikonka o'lchami va rangi CSS bilan; ikonka va matn birga; qulaylik (aria-hidden)
minutes: 20
w3s: css_icons css_icons_bootstrap css_icons_google
---

Ikonkalar — kichik belgilar: uy, savatcha, yurak, qidiruv. Ularni rasm sifatida emas, maxsus **shrift** sifatida ulash qulay: shunda ikonka matn kabi o'zgaradi — `color` bilan rang, `font-size` bilan o'lcham beriladi va har qanday o'lchamda tiniq ko'rinadi.

## Qoidalar

1. Ikonka kutubxonasi `<head>` ichida `<link rel="stylesheet" href="...">` bilan ulanadi. Internet kerak.
2. Ikonka odatda bo'sh `<i>` yoki `<span>` tegiga **class** berib qo'yiladi: `<i class="fa-solid fa-house"></i>`.
3. Ikonka shrift bo'lgani uchun `font-size` uning o'lchamini, `color` esa rangini o'zgartiradi.
4. **Font Awesome**: `fa-solid` (to'ldirilgan), `fa-regular` (chiziqli), `fa-brands` (brend logotiplari) + ikonka nomi (`fa-heart`).
5. **Bootstrap Icons**: `bi` + `bi-nomi` (`bi bi-star-fill`).
6. **Google Material Icons**: `class="material-icons"`, ikonka nomi esa teg **ichiga** matn sifatida yoziladi: `<span class="material-icons">home</span>`.
7. Bezak uchun ikonkaga `aria-hidden="true"` bering; ma'noli ikonka yolg'iz tursa (masalan, faqat ikonkali tugma), unga matnli tavsif (`aria-label`) qo'shing.

## Font Awesome

```html
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
<style>
  i { margin-right: 12px; }
</style>
<p>
  <i class="fa-solid fa-house" aria-hidden="true"></i>
  <i class="fa-solid fa-cart-shopping" aria-hidden="true"></i>
  <i class="fa-regular fa-heart" aria-hidden="true"></i>
  <i class="fa-solid fa-heart" aria-hidden="true"></i>
  <i class="fa-brands fa-github" aria-hidden="true"></i>
</p>
<p style="font-size: 32px; color: #dc2626;">
  <i class="fa-solid fa-heart" aria-hidden="true"></i>
  <i class="fa-solid fa-star" aria-hidden="true" style="color: #f59e0b;"></i>
  <i class="fa-solid fa-envelope" aria-hidden="true" style="color: #2563eb;"></i>
</p>
```

* birinchi qatorda ikonkalar matn o'lchamida, ota-element rangida;
* ikkinchi qatorda `font-size: 32px` hammasini kattalashtirdi, `color` esa har biriga o'z rangini berdi;
* `fa-regular fa-heart` — ichi bo'sh yurak, `fa-solid fa-heart` — to'ldirilgan yurak.

## Bootstrap Icons

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css">
<style>
  .qator { font-size: 28px; }
  .qator i { margin-right: 14px; }
</style>
<p class="qator">
  <i class="bi bi-search" aria-hidden="true"></i>
  <i class="bi bi-star" aria-hidden="true"></i>
  <i class="bi bi-star-fill" aria-hidden="true" style="color: #eab308;"></i>
  <i class="bi bi-bell-fill" aria-hidden="true" style="color: #7c3aed;"></i>
  <i class="bi bi-telephone" aria-hidden="true" style="color: #16a34a;"></i>
</p>
```

Bootstrap Icons'da to'ldirilgan varianti nom oxiridagi `-fill` bilan beriladi: `bi-star` — chiziqli, `bi-star-fill` — to'ldirilgan.

## Google Material Icons

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/icon?family=Material+Icons">
<style>
  .material-icons { vertical-align: middle; }
  .katta { font-size: 40px; color: #0891b2; }
</style>
<p>
  <span class="material-icons" aria-hidden="true">home</span> Bosh sahifa
</p>
<p>
  <span class="material-icons" aria-hidden="true">settings</span> Sozlamalar
</p>
<p>
  <span class="material-icons katta" aria-hidden="true">cloud</span>
  <span class="material-icons katta" aria-hidden="true">favorite</span>
  <span class="material-icons katta" aria-hidden="true">delete</span>
</p>
```

* Material Icons'da class bitta — `material-icons`, qaysi ikonka chiqishini teg ichidagi so'z belgilaydi (`home`, `settings`, `cloud`);
* `vertical-align: middle` ikonkani yonidagi matn bilan bir chiziqqa keltiradi.

## Ikonka va matn birga

```html
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
<style>
  .tugma { display: inline-block; padding: 8px 16px; background: #16a34a; color: white;
           border-radius: 6px; text-decoration: none; font-family: Arial; }
  .tugma i { margin-right: 6px; }
  .ikonkali { background: #e2e8f0; color: #0f172a; padding: 8px 11px; }
</style>
<a class="tugma" href="#"><i class="fa-solid fa-download" aria-hidden="true"></i>Yuklab olish</a>
<a class="tugma ikonkali" href="#" aria-label="Sozlamalar"><i class="fa-solid fa-gear" aria-hidden="true"></i></a>
```

* birinchi tugmada matn bor — ikonka faqat bezak, shuning uchun `aria-hidden="true"`;
* ikkinchi tugmada faqat ikonka. Ekran o'quvchi dastur nima o'qishini bilishi uchun havolaga `aria-label="Sozlamalar"` berildi.

## Nima qilish kerak

1. Bitta loyihada bitta ikonka kutubxonasini tanlang — har xil uslubdagi ikonkalar aralashib ketmasin.
2. Kerakli ikonka nomini kutubxona saytidagi qidiruvdan toping (fontawesome.com/icons, icons.getbootstrap.com, fonts.google.com/icons).
3. Ikonka o'lchami va rangini HTML'da emas, CSS'da class orqali bering.
4. Matnli tugmalardagi ikonkalarga `aria-hidden="true"`, faqat ikonkali tugmalarga `aria-label` qo'shing.

## O'zingizni tekshiring

```quiz
? Ikonka shrift bo'lsa, uning o'lchami qanday o'zgartiriladi?
- `width` bilan
+ `font-size` bilan
- `zoom` bilan
- `icon-size` bilan

? Font Awesome'da to'ldirilgan yurak qanday yoziladi?
- `<i class="fa-regular fa-heart"></i>`
+ `<i class="fa-solid fa-heart"></i>`
- `<i class="bi bi-heart"></i>`
- `<span class="material-icons">fa-heart</span>`

? Google Material Icons'da ikonka nomi qayerga yoziladi?
- class ichiga: `class="material-icons-home"`
+ teg ichiga matn sifatida: `<span class="material-icons">home</span>`
- `src` atributiga
- `alt` atributiga

? Bootstrap Icons'da to'ldirilgan yulduz?
- `bi bi-star`
+ `bi bi-star-fill`
- `bi-solid bi-star`
- `fa-solid fa-star`

? Faqat ikonkadan iborat havolaga nima qo'shish kerak?
- `title="ikonka"`
- `aria-hidden="true"`
+ ma'nosini aytadigan `aria-label`
- hech narsa
```

## Topshiriqlar

### 1. Ijtimoiy tarmoqlar · Oson

Font Awesome'ni ulang va uchta brend ikonkasini yonma-yon chiqaring: `fa-telegram`, `fa-instagram`, `fa-youtube`. O'lchami 30px, ranglari mos ravishda `#229ED9`, `#E1306C`, `#FF0000`.

```solution html
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
<style>
  .tarmoq { font-size: 30px; }
  .tarmoq i { margin-right: 14px; }
</style>
<p class="tarmoq">
  <i class="fa-brands fa-telegram" aria-hidden="true" style="color: #229ED9;"></i>
  <i class="fa-brands fa-instagram" aria-hidden="true" style="color: #E1306C;"></i>
  <i class="fa-brands fa-youtube" aria-hidden="true" style="color: #FF0000;"></i>
</p>
```

### 2. Reyting yulduzlari · Oson

Bootstrap Icons bilan 5 yulduzli reyting yasang: 3 ta to'ldirilgan (`bi-star-fill`), 1 ta yarim (`bi-star-half`), 1 ta bo'sh (`bi-star`). Hammasi sariq (`#f59e0b`), 24px.

```solution html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css">
<style>
  .reyting { font-size: 24px; color: #f59e0b; }
</style>
<p class="reyting" aria-label="5 dan 3.5 ball">
  <i class="bi bi-star-fill" aria-hidden="true"></i>
  <i class="bi bi-star-fill" aria-hidden="true"></i>
  <i class="bi bi-star-fill" aria-hidden="true"></i>
  <i class="bi bi-star-half" aria-hidden="true"></i>
  <i class="bi bi-star" aria-hidden="true"></i>
</p>
```

### 3. Ikonkali menyu · O'rtacha

Google Material Icons bilan vertikal menyu yozing: «Bosh sahifa» (`home`), «Xabarlar» (`mail`), «Profil» (`person`), «Chiqish» (`logout`). Ikonka va matn bir chiziqda, orasida 8px, har qator havoladan iborat.

```solution html
<link rel="stylesheet" href="https://fonts.googleapis.com/icon?family=Material+Icons">
<style>
  .menyu a { display: flex; align-items: center; gap: 8px; padding: 8px 10px; color: #1e293b; text-decoration: none; }
  .menyu .material-icons { font-size: 22px; color: #2563eb; }
</style>
<nav class="menyu">
  <a href="#"><span class="material-icons" aria-hidden="true">home</span>Bosh sahifa</a>
  <a href="#"><span class="material-icons" aria-hidden="true">mail</span>Xabarlar</a>
  <a href="#"><span class="material-icons" aria-hidden="true">person</span>Profil</a>
  <a href="#"><span class="material-icons" aria-hidden="true">logout</span>Chiqish</a>
</nav>
```

### 4. Aloqa kartasi · O'rtacha

Font Awesome bilan aloqa ma'lumotlarini chiqaring: telefon (`fa-phone`), email (`fa-envelope`), manzil (`fa-location-dot`). Har ikonka 20px kenglikdagi blokda markazlangan (matnlar bir chiziqdan boshlansin), rangi `#0f766e`.

```solution html
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
<style>
  .aloqa p { margin: 6px 0; font-family: Arial; }
  .aloqa i { width: 20px; text-align: center; margin-right: 8px; color: #0f766e; }
</style>
<div class="aloqa">
  <p><i class="fa-solid fa-phone" aria-hidden="true"></i>+998 90 123 45 67</p>
  <p><i class="fa-solid fa-envelope" aria-hidden="true"></i>maktab@example.uz</p>
  <p><i class="fa-solid fa-location-dot" aria-hidden="true"></i>Toshkent, Chilonzor tumani</p>
</div>
```

### 5. Ikonkali tugmalar paneli · Qiyin

Matn muharriri uchun asboblar paneli yasang: Bootstrap Icons bilan 5 ta faqat-ikonkali tugma (`bi-type-bold`, `bi-type-italic`, `bi-type-underline`, `bi-list-ul`, `bi-link-45deg`). Tugmalar 36×36px, kulrang fon, 6px yumaloq, ikonka markazda 18px. Har tugmada `aria-label` bo'lsin. Sichqoncha ustiga kelganda fon to'qroq bo'lsin.

```solution html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css">
<style>
  .panel { display: flex; gap: 6px; padding: 6px; background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; width: max-content; }
  .panel button {
    width: 36px;
    height: 36px;
    border: none;
    border-radius: 6px;
    background: #e2e8f0;
    font-size: 18px;
    display: flex;
    align-items: center;
    justify-content: center;
  }
  .panel button:hover { background: #cbd5e1; }
</style>
<div class="panel">
  <button type="button" aria-label="Qalin"><i class="bi bi-type-bold" aria-hidden="true"></i></button>
  <button type="button" aria-label="Kursiv"><i class="bi bi-type-italic" aria-hidden="true"></i></button>
  <button type="button" aria-label="Tagiga chizish"><i class="bi bi-type-underline" aria-hidden="true"></i></button>
  <button type="button" aria-label="Ro'yxat"><i class="bi bi-list-ul" aria-hidden="true"></i></button>
  <button type="button" aria-label="Havola"><i class="bi bi-link-45deg" aria-hidden="true"></i></button>
</div>
```
