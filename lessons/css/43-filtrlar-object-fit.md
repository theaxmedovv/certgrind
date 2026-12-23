---
title: Rasm filtrlari, shakllar, object-fit va object-position
part: advanced
summary: filter xususiyati — blur, brightness, contrast, grayscale, sepia, saturate, hue-rotate, invert, opacity, drop-shadow; bir nechta filtr; backdrop-filter (shisha effekti); rasm shakllari — clip-path (circle, ellipse, polygon, inset) va shape-outside; object-fit — fill, contain, cover, none, scale-down; object-position
minutes: 30
w3s: css3_image_filters css3_image_shapes css3_object-fit css3_object-position
---

Rasmni grafik dasturda tahrirlash shart emas: CSS uni xiralashtira, yoritib, kulrang yoki eski surat ko'rinishiga keltira oladi. Bundan tashqari, rasmni doira yoki yulduz shaklida kesish va berilgan o'lchamdagi ramkaga to'g'ri joylashtirish mumkin. Bu darsda shu vositalar — `filter`, `clip-path`, `object-fit` va `object-position` o'rganiladi.

## Qoidalar

1. `filter: funksiya(qiymat);` — rasmga (aslida istalgan elementga) effekt beradi. Bir nechta filtr probel bilan: `filter: grayscale(1) blur(2px);`.
2. Asosiy filtrlar: `blur(px)` — xiralik; `brightness()` — yorqinlik (1 — asl, 0.5 — qorong'iroq); `contrast()`; `grayscale()` — kulrang (0–1); `sepia()` — eski surat; `saturate()` — rang to'yinganligi; `hue-rotate(deg)` — ranglarni aylantirish; `invert()` — negativ; `opacity()`; `drop-shadow()`.
3. `drop-shadow()` shaffof joylarni hisobga oladi: soya `box-shadow` kabi to'rtburchak emas, rasmning shakli bo'yicha tushadi.
4. `backdrop-filter: blur(8px);` — elementning **orqasidagi** narsani xiralashtiradi (shisha effekti). Element foni yarim shaffof bo'lishi kerak.
5. `clip-path` — elementni shakl bo'yicha kesadi: `circle(50%)`, `ellipse(...)`, `inset(10px round 12px)`, `polygon(x1 y1, x2 y2, ...)`. `shape-outside` — float elementi atrofida matnni shakl bo'yicha oqizadi.
6. `object-fit` — `<img>` yoki `<video>` berilgan `width`/`height` ga qanday sig'ishi: `fill` (standart, cho'ziladi), `contain` (butun ko'rinadi), `cover` (qoplaydi, kesiladi), `none` (asl o'lchamda), `scale-down` (`none` yoki `contain` dan kichigi).
7. `object-position` — rasmning qaysi qismi ko'rinadi: `center` (standart), `top`, `left bottom`, `20% 80%`.

## Filtrlar

```html
<style>
  .f { display: inline-block; margin: 4px; text-align: center; font: 11px Arial; vertical-align: top; }
  .f img { display: block; width: 110px; height: 76px; object-fit: cover; border-radius: 6px; margin-bottom: 3px; }
</style>
<div class="f"><img src="/static/img/frontend/manzara.svg" alt="Asl rasm">asl</div>
<div class="f"><img src="/static/img/frontend/manzara.svg" alt="Xira" style="filter: blur(3px);">blur(3px)</div>
<div class="f"><img src="/static/img/frontend/manzara.svg" alt="Yorqin" style="filter: brightness(1.4);">brightness(1.4)</div>
<div class="f"><img src="/static/img/frontend/manzara.svg" alt="Qorong'i" style="filter: brightness(0.5);">brightness(0.5)</div>
<div class="f"><img src="/static/img/frontend/manzara.svg" alt="Kontrastli" style="filter: contrast(1.8);">contrast(1.8)</div>
<div class="f"><img src="/static/img/frontend/manzara.svg" alt="Kulrang" style="filter: grayscale(1);">grayscale(1)</div>
<div class="f"><img src="/static/img/frontend/manzara.svg" alt="Sepiya" style="filter: sepia(1);">sepia(1)</div>
<div class="f"><img src="/static/img/frontend/manzara.svg" alt="To'yingan" style="filter: saturate(2.5);">saturate(2.5)</div>
<div class="f"><img src="/static/img/frontend/manzara.svg" alt="Rang aylantirilgan" style="filter: hue-rotate(120deg);">hue-rotate(120deg)</div>
<div class="f"><img src="/static/img/frontend/manzara.svg" alt="Negativ" style="filter: invert(1);">invert(1)</div>
<div class="f"><img src="/static/img/frontend/manzara.svg" alt="Eski surat" style="filter: sepia(0.8) contrast(1.2) brightness(0.9);">uchta filtr</div>
```

* 1 (yoki 100%) — to'liq effekt, 0 — effekt yo'q; `brightness`, `contrast`, `saturate` da 1 dan katta qiymat effektni kuchaytiradi;
* oxirgi rasmda uchta filtr birga — «eski surat» effekti.

### drop-shadow va backdrop-filter

```html
<style>
  .ds { display: inline-block; width: 90px; margin: 10px 20px; vertical-align: middle; }
  .bs { box-shadow: 6px 6px 6px rgba(0, 0, 0, 0.4); }
  .dr { filter: drop-shadow(6px 6px 4px rgba(0, 0, 0, 0.4)); }
  .shisha-fon { position: relative; height: 150px; margin-top: 10px; border-radius: 12px; background: url("/static/img/frontend/manzara.svg") center / cover; }
  .shisha { position: absolute; top: 30px; left: 30px; width: 200px; padding: 16px; border-radius: 12px; color: white; font: 15px Arial;
            background: rgba(255, 255, 255, 0.2); border: 1px solid rgba(255, 255, 255, 0.4); backdrop-filter: blur(8px); }
</style>
<img class="ds bs" src="/static/img/frontend/olma.svg" alt="Olma — box-shadow">
<img class="ds dr" src="/static/img/frontend/olma.svg" alt="Olma — drop-shadow">
<div class="shisha-fon"><div class="shisha">Shisha effekti: orqadagi manzara xiralashgan</div></div>
```

* `box-shadow` — soya to'rtburchak ramka atrofida tushdi;
* `drop-shadow` — soya olmaning o'z shakli bo'yicha tushdi;
* `backdrop-filter` — blok orqasidagi rasm xiralashdi, blokning o'zi va matni aniq qoldi.

## clip-path va shape-outside

```html
<style>
  .c { width: 110px; height: 110px; object-fit: cover; margin: 6px; vertical-align: middle; }
</style>
<img class="c" src="/static/img/frontend/manzara.svg" alt="Doira" style="clip-path: circle(50%);">
<img class="c" src="/static/img/frontend/manzara.svg" alt="Ellips" style="clip-path: ellipse(50% 35% at 50% 50%);">
<img class="c" src="/static/img/frontend/manzara.svg" alt="Uchburchak" style="clip-path: polygon(50% 0, 100% 100%, 0 100%);">
<img class="c" src="/static/img/frontend/manzara.svg" alt="Romb" style="clip-path: polygon(50% 0, 100% 50%, 50% 100%, 0 50%);">
<img class="c" src="/static/img/frontend/manzara.svg" alt="Yulduz" style="clip-path: polygon(50% 0, 61% 35%, 98% 35%, 68% 57%, 79% 91%, 50% 70%, 21% 91%, 32% 57%, 2% 35%, 39% 35%);">
<img class="c" src="/static/img/frontend/manzara.svg" alt="Ichki kesim" style="clip-path: inset(12px round 20px);">
```

* `circle(50%)` — markazdan 50% radiusli doira;
* `polygon(...)` — har juftlik bitta nuqta (x y), chap yuqori burchakdan hisoblanadi: uchburchak 3 nuqta, romb 4, yulduz 10;
* `inset(12px round 20px)` — har tomondan 12px kesilgan, burchaklari yumaloq to'rtburchak.

```html
<style>
  .oqim { font: 14px/1.6 Arial; max-width: 420px; }
  .oqim img { float: left; width: 120px; height: 120px; margin-right: 12px; border-radius: 50%; object-fit: cover; shape-outside: circle(50%); }
</style>
<div class="oqim">
  <img src="/static/img/frontend/avatar.svg" alt="Muallif">
  <p>Bu matn doira shaklidagi rasm atrofida aylanib oqadi. Odatda float rasm atrofidagi matn to'rtburchak chegara bo'yicha joylashadi, lekin shape-outside xususiyati unga doira shaklini beradi. Natijada qatorlar rasmning egri chizig'iga yaqinlashib boradi va sahifa jurnal sahifasiga o'xshab ko'rinadi.</p>
</div>
```

## object-fit va object-position

Hamma rasmlar 130×80px, rasmning o'zi esa boshqa nisbatda:

```html
<style>
  .o { display: inline-block; margin: 4px; text-align: center; font: 11px Arial; vertical-align: top; }
  .o img { display: block; width: 130px; height: 80px; border: 2px solid #334155; background: #e2e8f0; margin-bottom: 3px; }
</style>
<div class="o"><img src="/static/img/frontend/mushuk.svg" alt="fill" style="object-fit: fill;">fill — cho'zildi</div>
<div class="o"><img src="/static/img/frontend/mushuk.svg" alt="contain" style="object-fit: contain;">contain</div>
<div class="o"><img src="/static/img/frontend/mushuk.svg" alt="cover" style="object-fit: cover;">cover</div>
<div class="o"><img src="/static/img/frontend/mushuk.svg" alt="none" style="object-fit: none;">none</div>
<div class="o"><img src="/static/img/frontend/mushuk.svg" alt="scale-down" style="object-fit: scale-down;">scale-down</div>
<br>
<div class="o"><img src="/static/img/frontend/manzara.svg" alt="cover top" style="object-fit: cover; object-position: top;">cover + top</div>
<div class="o"><img src="/static/img/frontend/manzara.svg" alt="cover bottom" style="object-fit: cover; object-position: bottom;">cover + bottom</div>
<div class="o"><img src="/static/img/frontend/manzara.svg" alt="contain left" style="object-fit: contain; object-position: left;">contain + left</div>
```

* `object-fit` — `background-size` ning `<img>` uchun o'xshashi (34-dars): `contain` va `cover` xuddi o'sha ma'noda;
* `object-position` — `cover` da rasmning qaysi qismi saqlanishini, `contain` da rasm ramkaning qaysi tomonida turishini belgilaydi.

## Nima qilish kerak

1. Galereya va kartalardagi rasmlarga bir xil o'lcham bering va `object-fit: cover` qo'llang — har xil nisbatdagi rasmlar bir xil ko'rinadi.
2. Rasm ustidagi matn uchun rasmni `brightness(0.6)` bilan qorong'ilashtiring.
3. Shaffof PNG/SVG ikonkalariga `drop-shadow` bering, `box-shadow` emas.
4. Profil rasmlarini `clip-path: circle(50%)` yoki `border-radius: 50%` bilan kesing.
5. Filtrlarni ko'p ishlatmang — har bir filtr brauzerni qo'shimcha ishlashga majbur qiladi.

## O'zingizni tekshiring

```quiz
? Rasmni kulrang qilish uchun?
- `filter: sepia(1);`
+ `filter: grayscale(1);`
- `filter: invert(1);`
- `filter: gray;`

? `filter: brightness(0.5);` nima qiladi?
+ Rasmni ikki baravar qorong'ilashtiradi
- Rasmni ikki baravar yorqin qiladi
- Rasmni yarmini yashiradi
- Rasmni yarim shaffof qiladi

? Shaffof fonli ikonkaga uning shakli bo'yicha soya berish uchun?
- `box-shadow`
- `text-shadow`
+ `filter: drop-shadow(...)`
- `outline`

? Rasm berilgan ramkani to'liq qoplasin, ortiqchasi kesilsin. Qaysi qiymat?
- `object-fit: contain;`
+ `object-fit: cover;`
- `object-fit: fill;`
- `object-fit: none;`

? `clip-path: polygon(50% 0, 100% 100%, 0 100%);` qanday shakl?
- Kvadrat
- Doira
+ Uchburchak
- Romb

? Element orqasidagi narsani xiralashtirish (shisha effekti) uchun?
- `filter: blur(8px);`
+ `backdrop-filter: blur(8px);`
- `opacity: 0.5;`
- `background-blur: 8px;`
```

## Topshiriqlar

### 1. Kulrangdan rangga · Oson

`manzara.svg` rasmini `grayscale(1)` bilan kulrang ko'rsating; hover'da 0.4 soniyada rangli bo'lsin.

```solution html
<style>
  img { width: 240px; filter: grayscale(1); transition: filter 0.4s; }
  img:hover { filter: grayscale(0); }
</style>
<img src="/static/img/frontend/manzara.svg" alt="Tog' manzarasi">
```

### 2. Bir xil o'lchamli galereya · Oson

Uchta har xil rasmni (`manzara.svg`, `mushuk.svg`, `olma.svg`) 140×140px qilib, `object-fit: cover` va 8px yumaloq burchak bilan yonma-yon ko'rsating.

```solution html
<style>
  .g img { width: 140px; height: 140px; object-fit: cover; border-radius: 8px; margin: 4px; }
</style>
<div class="g">
  <img src="/static/img/frontend/manzara.svg" alt="Manzara">
  <img src="/static/img/frontend/mushuk.svg" alt="Mushuk">
  <img src="/static/img/frontend/olma.svg" alt="Olma">
</div>
```

### 3. Filtrlar to'plami · O'rtacha

Bitta rasmni to'rt xil filtr bilan ko'rsating va har birining ostiga nomini yozing: «Eski surat» (`sepia(1) contrast(1.1)`), «Tun» (`brightness(0.5) hue-rotate(200deg)`), «Yorqin» (`saturate(1.8) brightness(1.1)`), «Negativ» (`invert(1)`).

```solution html
<style>
  .f { display: inline-block; margin: 6px; text-align: center; font: 13px Arial; }
  .f img { display: block; width: 130px; height: 90px; object-fit: cover; margin-bottom: 4px; }
</style>
<div class="f"><img src="/static/img/frontend/manzara.svg" alt="Eski surat" style="filter: sepia(1) contrast(1.1);">Eski surat</div>
<div class="f"><img src="/static/img/frontend/manzara.svg" alt="Tun" style="filter: brightness(0.5) hue-rotate(200deg);">Tun</div>
<div class="f"><img src="/static/img/frontend/manzara.svg" alt="Yorqin" style="filter: saturate(1.8) brightness(1.1);">Yorqin</div>
<div class="f"><img src="/static/img/frontend/manzara.svg" alt="Negativ" style="filter: invert(1);">Negativ</div>
```

### 4. Shakldagi rasmlar · O'rtacha

Uchta 120×120px rasmni `clip-path` bilan kesing: olti burchak (`polygon(25% 0, 75% 0, 100% 50%, 75% 100%, 25% 100%, 0 50%)`), doira va strelka (`polygon(0 20%, 60% 20%, 60% 0, 100% 50%, 60% 100%, 60% 80%, 0 80%)`).

```solution html
<style>
  img { width: 120px; height: 120px; object-fit: cover; margin: 6px; }
  .olti { clip-path: polygon(25% 0, 75% 0, 100% 50%, 75% 100%, 25% 100%, 0 50%); }
  .doira { clip-path: circle(50%); }
  .strelka { clip-path: polygon(0 20%, 60% 20%, 60% 0, 100% 50%, 60% 100%, 60% 80%, 0 80%); }
</style>
<img class="olti" src="/static/img/frontend/manzara.svg" alt="Olti burchak shaklida">
<img class="doira" src="/static/img/frontend/manzara.svg" alt="Doira shaklida">
<img class="strelka" src="/static/img/frontend/manzara.svg" alt="Strelka shaklida">
```

### 5. Shisha kartali banner · Qiyin

Balandligi 220px banner yasang: fon `manzara.svg` (`cover`), biroz qorong'ilashtirilgan — buning uchun bannerning `::before` psevdo-elementiga fon rasmi va `filter: brightness(0.7)` bering (`position: absolute; inset: 0; z-index: -1`, bannerda `position: relative; isolation: isolate`). Markazda shisha karta: yarim shaffof oq fon, `backdrop-filter: blur(10px)`, ingichka oq chegara, 16px yumaloq burchak, ichida sarlavha va izoh. Kartadagi olma ikonkasiga `drop-shadow` bering.

```solution html
<style>
  .banner { position: relative; isolation: isolate; height: 220px; display: flex; align-items: center; justify-content: center; border-radius: 14px; overflow: hidden; font-family: Arial; }
  .banner::before { content: ""; position: absolute; inset: 0; z-index: -1; background: url("/static/img/frontend/manzara.svg") center / cover; filter: brightness(0.7); }
  .shisha { display: flex; align-items: center; gap: 14px; padding: 16px 22px; border-radius: 16px; color: white;
            background: rgba(255, 255, 255, 0.18); border: 1px solid rgba(255, 255, 255, 0.45); backdrop-filter: blur(10px); }
  .shisha img { width: 50px; filter: drop-shadow(0 4px 6px rgba(0, 0, 0, 0.4)); }
  .shisha h2 { margin: 0 0 4px; }
  .shisha p { margin: 0; }
</style>
<div class="banner">
  <div class="shisha">
    <img src="/static/img/frontend/olma.svg" alt="">
    <div><h2>Kuzgi hosil</h2><p>Yangi uzilgan olmalar</p></div>
  </div>
</div>
```
