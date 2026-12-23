---
title: Ochiluvchi menyu (dropdown)
part: komponentlar
summary: Dropdown tuzilmasi — konteyner, tugma va yashirin kontent; :hover va :focus-within bilan ochish; position: absolute va z-index; o'ngga tekislangan dropdown; menyu ichida dropdown; rasm va izohli dropdown; <details> bilan bosib ochiladigan dropdown
minutes: 25
w3s: css_dropdowns css_dropdowns_advanced
---

Dropdown — sichqoncha ustiga kelganda yoki bosilganda ochiladigan qo'shimcha ro'yxat. Saytlarning menyusidagi «Kurslar ▾» bandi, profil belgisidagi «Sozlamalar / Chiqish» ro'yxati — hammasi dropdown. Uni JavaScript'siz, faqat CSS bilan qurish mumkin.

## Qoidalar

1. Tuzilma: konteyner (`.dropdown`) ichida ochuvchi element (tugma yoki havola) va yashirin kontent (`.dropdown-kontent`).
2. Konteynerga `position: relative`, kontentga `position: absolute` — kontent tugmaning ostida, boshqa elementlar ustida chiqadi.
3. Kontent odatda yashirin: `display: none`. Konteyner ustiga kelganda ko'rsatiladi: `.dropdown:hover .dropdown-kontent { display: block; }`.
4. Klaviatura bilan ham ochilishi uchun `:focus-within` qo'shing — ichidagi biror element fokusda bo'lsa, konteyner ham tanlangan hisoblanadi.
5. Kontentga `z-index` va soya (`box-shadow`) bering — u sahifa ustida, ajralib tursin.
6. O'ng chetdagi dropdown sahifadan chiqib ketmasligi uchun kontentga `left: auto; right: 0;`.
7. Telefonda `:hover` yo'q. Bosib ochiladigan oddiy dropdown uchun HTML'ning `<details>` va `<summary>` teglari qulay.

## Oddiy dropdown

```html
<style>
  .dropdown { position: relative; display: inline-block; font-family: Arial; }
  .dropdown button { padding: 10px 16px; background: #2563eb; color: white; border: none; border-radius: 6px; font-size: 15px; }
  .dropdown-kontent { display: none; position: absolute; top: 100%; left: 0; z-index: 10; min-width: 180px;
                      background: white; border: 1px solid #e2e8f0; border-radius: 6px; box-shadow: 0 8px 16px rgba(0, 0, 0, 0.15); }
  .dropdown-kontent a { display: block; padding: 10px 14px; color: #0f172a; text-decoration: none; }
  .dropdown-kontent a:hover { background: #f1f5f9; }
  .dropdown:hover .dropdown-kontent,
  .dropdown:focus-within .dropdown-kontent { display: block; }
</style>
<div class="dropdown">
  <button type="button">Kurslar ▾</button>
  <div class="dropdown-kontent">
    <a href="#">Python</a>
    <a href="#">HTML</a>
    <a href="#">CSS</a>
  </div>
</div>
<p style="margin-top: 130px;">Dropdown ochilganda bu matn ustida chiqadi.</p>
```

* `top: 100%` — kontent tugmaning aynan ostidan boshlanadi;
* hover konteynerga (`.dropdown`) qo'yilgan, tugmaga emas: sichqoncha tugmadan ro'yxatga tushganda ham u ochiq qoladi;
* **Tab** bilan tugmaga kelsangiz, `:focus-within` ro'yxatni ochadi va havolalar orasida yurish mumkin.

## Menyu ichida dropdown

```html
<style>
  .menyu { list-style: none; margin: 0; padding: 0; display: flex; background: #0f172a; font-family: Arial; }
  .menyu > li { position: relative; }
  .menyu > li > a { display: block; padding: 12px 16px; color: white; text-decoration: none; }
  .menyu > li:hover > a { background: #334155; }
  .ichki { display: none; position: absolute; top: 100%; left: 0; z-index: 10; list-style: none; margin: 0; padding: 4px 0;
           min-width: 170px; background: white; box-shadow: 0 6px 14px rgba(0, 0, 0, 0.2); }
  .ichki a { display: block; padding: 8px 14px; color: #0f172a; text-decoration: none; }
  .ichki a:hover { background: #e0f2fe; }
  .menyu > li:hover .ichki, .menyu > li:focus-within .ichki { display: block; }
  .menyu .ong { margin-left: auto; }
  .menyu .ong .ichki { left: auto; right: 0; }
</style>
<ul class="menyu">
  <li><a href="#">Bosh sahifa</a></li>
  <li><a href="#">Darslar ▾</a>
    <ul class="ichki"><li><a href="#">Python</a></li><li><a href="#">HTML</a></li><li><a href="#">CSS</a></li></ul>
  </li>
  <li class="ong"><a href="#">Profil ▾</a>
    <ul class="ichki"><li><a href="#">Sozlamalar</a></li><li><a href="#">Chiqish</a></li></ul>
  </li>
</ul>
<div style="height: 120px;"></div>
```

* har `li` — o'z ichki ro'yxati uchun sanoq nuqtasi (`position: relative`);
* «Profil» o'ng chetda turgani uchun uning ro'yxati `right: 0` bilan o'ng tomonga tekislandi — aks holda u sahifadan chiqib ketardi.

## Rasm va izohli dropdown

```html
<style>
  .rasmli { position: relative; display: inline-block; }
  .rasmli img { width: 120px; display: block; border-radius: 8px; }
  .rasmli .katta { display: none; position: absolute; top: 0; left: 130px; z-index: 5; width: 240px; padding: 8px;
                   background: white; border: 1px solid #e2e8f0; box-shadow: 0 6px 16px rgba(0, 0, 0, 0.15); border-radius: 8px; }
  .rasmli .katta img { width: 100%; }
  .rasmli .katta p { margin: 6px 0 0; font: 14px Arial; text-align: center; }
  .rasmli:hover .katta { display: block; }
</style>
<div class="rasmli">
  <img src="/static/img/frontend/manzara.svg" alt="Tog' manzarasi">
  <div class="katta">
    <img src="/static/img/frontend/manzara.svg" alt="Tog' manzarasi — katta">
    <p>Chimyon tog'lari, kuz</p>
  </div>
</div>
```

Kichik rasm ustiga kelganda yonida katta nusxasi va izohi chiqadi.

## Bosib ochiladigan dropdown

```html
<style>
  details.dd { position: relative; display: inline-block; font-family: Arial; }
  details.dd summary { list-style: none; cursor: pointer; padding: 8px 14px; background: #f1f5f9; border: 1px solid #cbd5e1; border-radius: 6px; }
  details.dd summary::-webkit-details-marker { display: none; }
  details.dd summary::after { content: " ▾"; }
  details.dd[open] summary::after { content: " ▴"; }
  details.dd .ro { position: absolute; top: 110%; left: 0; z-index: 5; min-width: 160px; background: white;
                   border: 1px solid #e2e8f0; border-radius: 6px; box-shadow: 0 6px 14px rgba(0, 0, 0, 0.12); }
  details.dd .ro a { display: block; padding: 8px 12px; color: #0f172a; text-decoration: none; }
  details.dd .ro a:hover { background: #f1f5f9; }
</style>
<details class="dd">
  <summary>Til: O'zbekcha</summary>
  <div class="ro">
    <a href="#">O'zbekcha</a>
    <a href="#">Русский</a>
    <a href="#">English</a>
  </div>
</details>
<div style="height: 120px;"></div>
```

* `<details>` bosilganda ochiladi, yana bosilganda yopiladi — telefonda ham ishlaydi;
* ochiq holatda unga `open` atributi qo'shiladi, `details[open]` selektori bilan strelkani almashtirish mumkin;
* `list-style: none` va `::-webkit-details-marker` — standart uchburchak belgini olib tashlaydi.

## Nima qilish kerak

1. Dropdown konteyneriga `position: relative`, kontentiga `position: absolute; top: 100%;` yozing.
2. `:hover` bilan birga `:focus-within` ni ham qo'shing — klaviatura bilan ishlaydiganlar ham menyuni ocha olsin.
3. Kontentga oq fon, soya va `z-index` bering.
4. O'ng chetdagi dropdown'larni `right: 0` bilan tekislang.
5. Telefon foydalanuvchilari ko'p bo'lsa, bosib ochiladigan `<details>` variantini tanlang.

## O'zingizni tekshiring

```quiz
? Dropdown kontenti tugmaga nisbatan joylashishi uchun konteynerga nima beriladi?
- `position: absolute;`
+ `position: relative;`
- `display: none;`
- `float: left;`

? Nega `:hover` tugmaga emas, butun konteynerga qo'yiladi?
- Tugmada hover ishlamaydi
+ Sichqoncha tugmadan ro'yxatga tushganda ham menyu ochiq qolishi uchun
- Konteyner tezroq ishlaydi
- Bunday farq yo'q

? Klaviatura bilan ochish uchun qaysi psevdo-klass qo'shiladi?
- `:active`
- `:checked`
+ `:focus-within`
- `:visited`

? O'ng chetdagi dropdown sahifadan chiqmasligi uchun kontentga?
- `left: 0;`
+ `left: auto; right: 0;`
- `float: right;`
- `margin-left: auto;`

? Telefonda ham bosib ochiladigan dropdown uchun qaysi HTML teglari qulay?
- `<select>` va `<option>` faqat
+ `<details>` va `<summary>`
- `<nav>` va `<ul>`
- `<dialog>` va `<p>`
```

## Topshiriqlar

### 1. Profil dropdown'i · Oson

«Profil ▾» tugmasi ustiga kelganda ostida 3 havolali ro'yxat chiqsin: «Mening sahifam», «Sozlamalar», «Chiqish». Ro'yxat oq fonli, soyali, minimal kengligi 160px.

```solution html
<style>
  .dd { position: relative; display: inline-block; }
  .dd button { padding: 8px 14px; }
  .kontent { display: none; position: absolute; top: 100%; left: 0; min-width: 160px; background: white; box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2); z-index: 1; }
  .kontent a { display: block; padding: 8px 12px; color: black; text-decoration: none; }
  .kontent a:hover { background: #f1f5f9; }
  .dd:hover .kontent, .dd:focus-within .kontent { display: block; }
</style>
<div class="dd">
  <button type="button">Profil ▾</button>
  <div class="kontent">
    <a href="#">Mening sahifam</a>
    <a href="#">Sozlamalar</a>
    <a href="#">Chiqish</a>
  </div>
</div>
<div style="height: 110px;"></div>
```

### 2. Bosib ochiladigan saralash · Oson

`<details>` bilan «Saralash» dropdown'ini yasang: ichida «Narx bo'yicha», «Nom bo'yicha», «Yangi qo'shilgan» havolalari. Ro'yxat absolute, oq fon, chegarali.

```solution html
<style>
  details { position: relative; display: inline-block; }
  summary { cursor: pointer; padding: 6px 12px; border: 1px solid #cbd5e1; border-radius: 6px; }
  .ro { position: absolute; top: 110%; left: 0; min-width: 170px; background: white; border: 1px solid #cbd5e1; z-index: 1; }
  .ro a { display: block; padding: 6px 10px; color: #0f172a; text-decoration: none; }
</style>
<details>
  <summary>Saralash</summary>
  <div class="ro">
    <a href="#">Narx bo'yicha</a>
    <a href="#">Nom bo'yicha</a>
    <a href="#">Yangi qo'shilgan</a>
  </div>
</details>
<div style="height: 110px;"></div>
```

### 3. Menyudagi dropdown · O'rtacha

Gorizontal menyu (3 band, to'q fon) yozing. O'rtadagi «Fanlar ▾» bandida 4 ta fan ro'yxati ochilsin (`:hover` va `:focus-within`). Ro'yxat bandlari hover'da och ko'k fonli.

```solution html
<style>
  .menyu { list-style: none; margin: 0; padding: 0; display: flex; background: #1e3a8a; }
  .menyu > li { position: relative; }
  .menyu > li > a { display: block; padding: 12px 16px; color: white; text-decoration: none; }
  .fanlar { display: none; position: absolute; top: 100%; left: 0; list-style: none; margin: 0; padding: 0; min-width: 160px; background: white; box-shadow: 0 6px 12px rgba(0, 0, 0, 0.2); z-index: 1; }
  .fanlar a { display: block; padding: 8px 12px; color: #0f172a; text-decoration: none; }
  .fanlar a:hover { background: #dbeafe; }
  .menyu > li:hover .fanlar, .menyu > li:focus-within .fanlar { display: block; }
</style>
<ul class="menyu">
  <li><a href="#">Bosh sahifa</a></li>
  <li><a href="#">Fanlar ▾</a>
    <ul class="fanlar">
      <li><a href="#">Matematika</a></li>
      <li><a href="#">Fizika</a></li>
      <li><a href="#">Kimyo</a></li>
      <li><a href="#">Biologiya</a></li>
    </ul>
  </li>
  <li><a href="#">Aloqa</a></li>
</ul>
<div style="height: 150px;"></div>
```

### 4. O'ngdagi dropdown · O'rtacha

Sahifaning o'ng chetida turgan «🔔» bildirishnoma tugmasi yasang (konteyner `margin-left: auto` li flex qatorda). Ostida 240px kenglikdagi bildirishnomalar ro'yxati ochilsin va o'ng tomonga tekislansin (`right: 0`).

```solution html
<style>
  .qator { display: flex; padding: 8px; background: #f8fafc; }
  .bildirish { position: relative; margin-left: auto; }
  .bildirish button { font-size: 18px; padding: 6px 10px; }
  .ro { display: none; position: absolute; top: 100%; right: 0; width: 240px; background: white; border: 1px solid #e2e8f0; box-shadow: 0 6px 14px rgba(0, 0, 0, 0.15); z-index: 1; }
  .ro p { margin: 0; padding: 10px; border-bottom: 1px solid #f1f5f9; font-size: 14px; }
  .bildirish:hover .ro, .bildirish:focus-within .ro { display: block; }
</style>
<div class="qator">
  <div class="bildirish">
    <button type="button" aria-label="Bildirishnomalar">🔔</button>
    <div class="ro">
      <p>Yangi dars qo'shildi: Flexbox</p>
      <p>Testdan 9/10 ball oldingiz</p>
      <p>Ustoz izoh qoldirdi</p>
    </div>
  </div>
</div>
<div style="height: 140px;"></div>
```

### 5. Mega-menyu · Qiyin

Gorizontal menyudagi «Kurslar ▾» bandi ustiga kelganda keng panel ochilsin: kengligi 420px, ichida 3 ta ustun (flex), har ustunda sarlavha (`h4`) va 2–3 havola. Panel oq, soyali, 10px yumaloq, ustunlar orasida 16px. Klaviatura bilan ham ochilsin.

```solution html
<style>
  .menyu { list-style: none; margin: 0; padding: 0; display: flex; background: #0f172a; font-family: Arial; }
  .menyu > li { position: relative; }
  .menyu > li > a { display: block; padding: 12px 16px; color: white; text-decoration: none; }
  .mega { display: none; position: absolute; top: 100%; left: 0; z-index: 10; width: 420px; padding: 14px; gap: 16px;
          background: white; border-radius: 10px; box-shadow: 0 10px 24px rgba(0, 0, 0, 0.2); }
  .mega div { flex: 1; }
  .mega h4 { margin: 0 0 6px; color: #2563eb; }
  .mega a { display: block; padding: 4px 0; color: #334155; text-decoration: none; }
  .mega a:hover { color: #2563eb; }
  .menyu > li:hover .mega, .menyu > li:focus-within .mega { display: flex; }
</style>
<ul class="menyu">
  <li><a href="#">Bosh sahifa</a></li>
  <li><a href="#">Kurslar ▾</a>
    <div class="mega">
      <div><h4>Dasturlash</h4><a href="#">Python</a><a href="#">JavaScript</a></div>
      <div><h4>Veb</h4><a href="#">HTML</a><a href="#">CSS</a><a href="#">Dizayn</a></div>
      <div><h4>Boshqa</h4><a href="#">Robototexnika</a><a href="#">Matematika</a></div>
    </div>
  </li>
  <li><a href="#">Aloqa</a></li>
</ul>
<div style="height: 160px;"></div>
```
