---
title: Box model: quti modeli
part: css-asoslari
summary: content, padding, border va margin; qisqa yozuvlar; box-sizing; width va max-width; markazlash; margin qo'shilishi; border-radius va box-shadow
minutes: 30
---

CSS'ning eng muhim siri: sahifadagi **har bir element — to'rtburchak quti**. Sarlavha ham, paragraf ham, rasm ham, hatto bitta havola ham. Har bir quti to'rt qatlamdan iborat va ularni tushunsangiz, elementlar orasidagi har qanday bo'shliqni boshqara olasiz. Bu tushuncha **box model** (quti modeli) deyiladi.

## Qoidalar

1. Har bir quti to'rt qatlamdan iborat: **content** (mazmun), **padding** (ichki bo'shliq), **border** (chegara), **margin** (tashqi bo'shliq).
2. `padding` — chegaraning **ichidagi** bo'shliq, element foni bilan to'ladi. `margin` — chegaradan **tashqaridagi** bo'shliq, u doim shaffof.
3. Qisqa yozuvda qiymatlar soat mili bo'yicha: **tepa, o'ng, past, chap** (`margin: 10px 20px 30px 40px`). Ikki qiymat: tepa-past va o'ng-chap (`padding: 10px 20px`).
4. Standart holatda `width` faqat mazmunning kengligi — padding va border unga **qo'shiladi**. Shuning uchun har bir loyiha `* { box-sizing: border-box; }` bilan boshlanadi.
5. Blokni markazga qo'yish: kenglik (`width` yoki `max-width`) va `margin: 0 auto`.
6. Ustma-ust turgan ikki blokning vertikal marginlari qo'shilmaydi — **kattasi** qoladi (margin collapse).
7. Chegara uch qismdan iborat: `border: 2px solid red` — qalinlik, uslub, rang. Uslubsiz chegara ko'rinmaydi.
8. Burchaklar `border-radius` bilan yumaloqlanadi, soya `box-shadow` bilan beriladi; ular qutining o'lchamini o'zgartirmaydi.

## Qutining to'rt qatlami

```text
┌─────────────────── margin (tashqi bo'shliq) ───────────────────┐
│   ┌─────────────── border (chegara) ───────────────────────┐   │
│   │   ┌─────────── padding (ichki bo'shliq) ───────────┐   │   │
│   │   │                                                │   │   │
│   │   │          content (matn, rasm — mazmun)         │   │   │
│   │   │                                                │   │   │
│   │   └────────────────────────────────────────────────┘   │   │
│   └────────────────────────────────────────────────────────┘   │
└────────────────────────────────────────────────────────────────┘
```

```html
<style>
  .quti {
    width: 220px;
    padding: 20px;
    border: 6px solid #6366f1;
    margin: 30px;
    background-color: #e0e7ff;
    font-family: Arial, sans-serif;
  }
</style>
<div class="quti">Mazmun. Fon padding'ni ham qoplaydi, margin esa shaffof.</div>
<p>Qutidan keyingi matn — 30px uzoqlikda.</p>
```

`padding`, `border` va `margin` qiymatlarini birma-bir o'zgartirib, qaysi bo'shliq qayerda ekanini kuzating.

!!! tip "DevTools'da quti modeli"
    `F12` → **Elements** da elementni tanlang, **Styles** ning eng pastida (yoki **Computed** bo'limida) rangli quti chizmasi bor: margin — to'q sariq, border — sariq, padding — yashil, content — ko'k. Sahifada element ustiga sichqonchani olib borsangiz, shu qatlamlar ranglar bilan ko'rinadi.

## padding va margin: tomonlar va qisqa yozuv

Har bir tomonni alohida berish mumkin:

```css
padding-top: 10px;
padding-right: 20px;
padding-bottom: 10px;
padding-left: 20px;
```

Lekin qisqa yozuv qulayroq:

| Yozuv | Ma'nosi |
|---|---|
| `padding: 10px;` | to'rt tomon — 10px |
| `padding: 10px 20px;` | tepa va past — 10px, o'ng va chap — 20px |
| `padding: 10px 20px 30px;` | tepa — 10, o'ng va chap — 20, past — 30 |
| `padding: 10px 20px 30px 40px;` | tepa, o'ng, past, chap (soat mili bo'yicha) |

```html
<style>
  p { background-color: #fef3c7; border: 1px solid #f59e0b; font-family: Arial, sans-serif; }
  .bir { padding: 10px; }
  .ikki { padding: 10px 40px; }
  .tort { padding: 0 0 20px 60px; }
</style>
<p class="bir">padding: 10px</p>
<p class="ikki">padding: 10px 40px</p>
<p class="tort">padding: 0 0 20px 60px</p>
```

## Chegara

```html
<style>
  div { padding: 8px; margin-bottom: 8px; font-family: Arial, sans-serif; }
  .a { border: 3px solid #ef4444; }
  .b { border: 3px dashed #22c55e; }
  .c { border: 3px dotted #3b82f6; }
  .d { border: 6px double #a855f7; }
  .e { border-bottom: 4px solid #f59e0b; }
  .f { border-left: 8px solid #0ea5e9; background-color: #e0f2fe; }
</style>
<div class="a">solid — tutash</div>
<div class="b">dashed — shtrix</div>
<div class="c">dotted — nuqtali</div>
<div class="d">double — qo'sh</div>
<div class="e">faqat pastki chegara</div>
<div class="f">faqat chap chegara — eslatma bloki uchun qulay</div>
```

## box-sizing: o'lchamni to'g'ri hisoblash

Ikkala qutiga ham `width: 200px` berilgan. Lekin birinchisi kengroq chiqdi — nega?

```html
<style>
  .q { width: 200px; padding: 20px; border: 5px solid #334155; margin-bottom: 10px; background-color: #cbd5e1; font-family: Arial, sans-serif; }
  .standart { box-sizing: content-box; }
  .tuzatilgan { box-sizing: border-box; }
</style>
<div class="q standart">content-box: 250px</div>
<div class="q tuzatilgan">border-box: aynan 200px</div>
```

* `content-box` (standart): 200 (mazmun) + 2 × 20 (padding) + 2 × 5 (border) = **250px**;
* `border-box`: padding va border 200px ning **ichida** hisoblanadi — kenglik aynan 200px.

Shuning uchun deyarli har bir saytning CSS'i shunday boshlanadi:

```css
*, *::before, *::after {
  box-sizing: border-box;
}
```

## Kenglik, balandlik va markazlash

* `width` / `height` — aniq o'lcham;
* `max-width` — «bundan kengaymasin»: katta ekranda cheklanadi, kichik ekranda torayadi;
* `min-height` — «kamida shuncha baland»;
* `margin: 0 auto` — chap va o'ng margin teng bo'linadi, blok markazga keladi.

```html
<style>
  .sahifa {
    max-width: 360px;
    margin: 0 auto;
    padding: 16px;
    background-color: #f0fdf4;
    border: 2px solid #22c55e;
    font-family: Arial, sans-serif;
  }
</style>
<div class="sahifa">
  Men markazdaman. Kengligim 360px dan oshmaydi, natija oynasi torroq bo'lsa — torayaman. «Telefon» tugmasini bosib ko'ring.
</div>
```

!!! warning "margin: auto faqat kenglik bilan ishlaydi"
    Blok elementning kengligi berilmasa, u butun joyni egallaydi — markazlash uchun bo'sh joy qolmaydi. Avval `width` yoki `max-width`, keyin `margin: 0 auto`.

## Marginlarning qo'shilishi

Ikki blok ustma-ust tursa, ularning vertikal marginlari **qo'shilmaydi** — kattasi qoladi:

```html
<style>
  .birinchi { margin-bottom: 30px; background-color: #fecaca; padding: 8px; }
  .ikkinchi { margin-top: 20px; background-color: #bfdbfe; padding: 8px; }
</style>
<div class="birinchi">margin-bottom: 30px</div>
<div class="ikkinchi">margin-top: 20px — oradagi masofa 50px emas, 30px</div>
```

Bu holat faqat **vertikal** marginlarda bo'ladi. Gorizontal marginlar har doim qo'shiladi.

## Yumaloq burchaklar va soya

```html
<style>
  .karta {
    width: 220px;
    padding: 16px;
    border-radius: 16px;
    box-shadow: 0 8px 20px rgb(0 0 0 / 20%);
    background-color: white;
    font-family: Arial, sans-serif;
    margin: 12px;
  }
  .doira {
    width: 90px;
    height: 90px;
    border-radius: 50%;
    border: 4px solid #6366f1;
  }
</style>
<div class="karta">Burchaklari 16px yumaloq va ostida yumshoq soya bor.</div>
<img class="doira" src="/static/img/frontend/mushuk.svg" alt="Mushuk">
```

* `border-radius: 50%` — kvadratni doiraga aylantiradi (avatarlar uchun);
* `box-shadow: 0 8px 20px rgb(0 0 0 / 20%)` — gorizontal siljish, vertikal siljish, xiralik, rang.

## Nima qilish kerak

1. `style.css` ning eng boshiga `*, *::before, *::after { box-sizing: border-box; }` yozing.
2. Sahifangizning asosiy mazmunini bitta `<div class="sahifa">` (yoki `<main>`) ichiga oling va unga `max-width: 800px; margin: 0 auto; padding: 1rem;` bering.
3. Bir nechta blokni kartochkaga aylantiring: `padding`, `border-radius`, `box-shadow`.
4. Kartochkalar orasiga `margin-bottom` bilan bo'shliq qo'shing.
5. `F12` da kartochkani tanlab, quti modeli chizmasida padding va margin qiymatlarini tekshiring.
6. `box-sizing` qatorini vaqtincha o'chirib qo'ying va o'lchamlar qanday o'zgarishini kuzating, keyin qaytaring.

## O'zingizni tekshiring

```quiz
? Chegaraning **ichidagi**, element foni bilan to'ladigan bo'shliq qaysi?
+ `padding`
- `margin`
- `border`
- `outline`

? `margin: 10px 20px;` nimani bildiradi?
- Tepa — 10px, qolganlari — 20px
+ Tepa va past — 10px, o'ng va chap — 20px
- Chap — 10px, o'ng — 20px
- Hamma tomon — 30px

? Standart holatda (`content-box`) bu qutining to'liq kengligi necha piksel?
| .q { width: 100px; padding: 10px; border: 5px solid black; }
- 100px
- 115px
+ 130px
- 110px
> 100 + 10 + 10 + 5 + 5 = 130. `border-box` da esa 100px bo'lardi.

? Blokni gorizontal markazga qo'yish uchun nima kerak?
- `text-align: center;`
- `margin: auto 0;`
+ `max-width` (yoki `width`) va `margin: 0 auto;`
- `padding: auto;`

? Yuqoridagi blokda `margin-bottom: 40px`, pastdagisida `margin-top: 25px`. Oradagi masofa qancha?
- 65px
+ 40px
- 25px
- 15px
> Vertikal marginlar qo'shilmaydi — kattasi qoladi.

? Kvadrat rasmni doiraga aylantirish uchun nima yoziladi?
- `border: circle;`
+ `border-radius: 50%;`
- `shape: round;`
- `border-radius: 100px 0;`
```

## Topshiriqlar

### 1. Tugma qutisi · Oson

`tugma` klassli havolani tugmaga o'xshatib bezang: ichki bo'shliq (tepa-past 10px, o'ng-chap 24px), 2px chegara, yumaloq burchaklar (8px) va fon rangi.

```html
<a href="#" class="tugma">Boshlash</a>
```

```solution html
<style>
  .tugma {
    padding: 10px 24px;
    border: 2px solid #4338ca;
    border-radius: 8px;
    background-color: #6366f1;
    color: white;
    text-decoration: none;
    font-family: Arial, sans-serif;
  }
</style>
<a href="#" class="tugma">Boshlash</a>
```

### 2. Markazdagi kartochka · Oson

Kartochkaning kengligi ko'pi bilan 300px bo'lsin va u markazda tursin. Ichki bo'shliq 20px, yumaloq burchaklar va soya qo'shing.

```html
<div class="karta">
  <h3>Kun maslahati</h3>
  <p>Har kuni 20 daqiqa kitob o'qing.</p>
</div>
```

```solution html
<style>
  .karta {
    max-width: 300px;
    margin: 0 auto;
    padding: 20px;
    border-radius: 12px;
    box-shadow: 0 4px 12px rgb(0 0 0 / 15%);
    font-family: Arial, sans-serif;
  }
</style>
<div class="karta">
  <h3>Kun maslahati</h3>
  <p>Har kuni 20 daqiqa kitob o'qing.</p>
</div>
```

### 3. Nega sig'madi? · O'rtacha

Ikkita 50% kenglikdagi blok yonma-yon sig'ishi kerak edi, lekin ikkinchisi pastga tushib ketdi (bu yerda `display: inline-block` — elementlarni yonma-yon qo'yadi, uni 15-darsda o'rganamiz). Bitta qator CSS qo'shib, muammoni hal qiling va izohda sababini yozing.

```html
<style>
  .yarim {
    display: inline-block;
    width: 50%;
    padding: 12px;
    border: 3px solid #0ea5e9;
    background-color: #e0f2fe;
    font-family: Arial, sans-serif;
  }
</style>
<div class="yarim">Chap</div><div class="yarim">O'ng</div>
```

```solution html
<style>
  /* Sabab: content-box da har bir blok 50% + 2×12px + 2×3px — ya'ni 50% dan keng,
     ikkalasi birga 100% dan oshib ketadi. border-box padding va border'ni 50% ichiga oladi. */
  * { box-sizing: border-box; }
  .yarim {
    display: inline-block;
    width: 50%;
    padding: 12px;
    border: 3px solid #0ea5e9;
    background-color: #e0f2fe;
    font-family: Arial, sans-serif;
  }
</style>
<div class="yarim">Chap</div><div class="yarim">O'ng</div>
```

### 4. Profil kartochkasi · O'rtacha

Profil kartochkasi yasang: markazda (`max-width: 280px`), oq fon, yumaloq burchaklar va soya. Ichida doira shaklidagi avatar (`avatar.svg`, 100px, 4px chegara), ism va qisqa matn. Avatar va matn markazda bo'lsin.

```solution html
<style>
  * { box-sizing: border-box; }
  body { background-color: #f1f5f9; font-family: Arial, sans-serif; }
  .profil {
    max-width: 280px;
    margin: 20px auto;
    padding: 24px;
    background-color: white;
    border-radius: 20px;
    box-shadow: 0 10px 25px rgb(0 0 0 / 12%);
    text-align: center;
  }
  .profil img {
    width: 100px;
    height: 100px;
    border-radius: 50%;
    border: 4px solid #8b5cf6;
  }
  .profil h3 { margin: 12px 0 4px; }
  .profil p { margin: 0; color: #64748b; }
</style>
<div class="profil">
  <img src="/static/img/frontend/avatar.svg" alt="Aziza Karimova">
  <h3>Aziza Karimova</h3>
  <p>7-A sinf · yosh veb dasturchi</p>
</div>
```

### 5. Tariflar · Qiyin

Internet tariflari uchun uchta kartochka yasang:

* hamma elementlar uchun `box-sizing: border-box`;
* har bir `.tarif` — ko'pi bilan 300px, markazda, ichki bo'shliq qisqa yozuvda ikki qiymat bilan (tepa-past 20px, o'ng-chap 24px), 2px chegara, yumaloq burchaklar;
* kartochkalar orasida 24px masofa — izohda nega `margin-bottom: 24px` va `margin-top: 24px` ni birga yozsangiz ham masofa 48px bo'lmasligini tushuntiring;
* `tavsiya` klassli o'rtadagi kartochka: qalinroq rangli chegara va soya;
* tavsiya kartochkasida «Tavsiya etamiz» yozuvi — `span` ga `padding` va `border-radius` berilgan kichik belgi;
* narx katta shriftda, `/oy` qismi kichik va kulrang.

```solution html
<style>
  *, *::before, *::after { box-sizing: border-box; }
  body { background-color: #f8fafc; font-family: Arial, sans-serif; }
  /* Vertikal marginlar qo'shilmaydi (margin collapse): 24px va 24px yonma-yon kelsa,
     masofa 48px emas, kattasi — 24px bo'ladi. Shuning uchun bitta tomon kifoya. */
  .tarif {
    max-width: 300px;
    margin: 0 auto 24px;
    padding: 20px 24px;
    border: 2px solid #cbd5e1;
    border-radius: 16px;
    background-color: white;
  }
  .tarif h3 { margin: 0 0 8px; }
  .narx { font-size: 32px; font-weight: bold; margin: 8px 0; }
  .narx small { font-size: 16px; color: gray; font-weight: normal; }
  .tavsiya {
    border: 4px solid #8b5cf6;
    box-shadow: 0 12px 30px rgb(139 92 246 / 30%);
  }
  .belgi {
    padding: 4px 10px;
    border-radius: 999px;
    background-color: #8b5cf6;
    color: white;
    font-size: 12px;
  }
</style>
<div class="tarif">
  <h3>Start</h3>
  <p class="narx">50 000 <small>so'm/oy</small></p>
  <p>10 GB internet</p>
</div>
<div class="tarif tavsiya">
  <span class="belgi">Tavsiya etamiz</span>
  <h3>Optimal</h3>
  <p class="narx">80 000 <small>so'm/oy</small></p>
  <p>30 GB internet va cheksiz qo'ng'iroqlar</p>
</div>
<div class="tarif">
  <h3>Maksimal</h3>
  <p class="narx">120 000 <small>so'm/oy</small></p>
  <p>Cheksiz internet</p>
</div>
```
