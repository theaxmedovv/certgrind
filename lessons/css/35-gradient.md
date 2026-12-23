---
title: Rang kalit so'zlari va gradientlar — chiziqli, radial, konusli
part: advanced
summary: Shaffoflikli ranglar (rgba, hsla, opacity) takrori; kalit so'zlar — transparent, currentColor, inherit; linear-gradient (yo'nalish, burchak, ko'p rang, rang to'xtash nuqtalari, shaffoflik, repeating-linear-gradient); radial-gradient (shakli, o'lchami, markazi); conic-gradient (doiraviy diagramma, rang g'ildiragi)
minutes: 30
w3s: css3_colors css_colors_keywords css3_gradients css3_gradients_radial css3_gradients_conic
---

Gradient — bir rangdan boshqasiga silliq o'tish. CSS'da gradient **rasm** hisoblanadi: u `background-image` (yoki `background`) ga beriladi va hech qanday fayl yuklamaydi. Gradientlar tugmalar, bannerlar, fonlar va hatto diagrammalar yasash uchun ishlatiladi. Darsni rang kalit so'zlaridan boshlaymiz — ular gradientlarda ham kerak bo'ladi.

## Qoidalar

1. `transparent` — butunlay shaffof rang (`rgba(0, 0, 0, 0)` bilan bir xil). Gradientda rangni yo'q qilib borish uchun qulay.
2. `currentColor` — elementning joriy `color` qiymati. Chegara, soya yoki SVG rangini matn rangiga bog'lash uchun.
3. `linear-gradient(yo'nalish, rang1, rang2, ...)` — to'g'ri chiziq bo'ylab o'tish. Yo'nalish: `to right`, `to bottom right` yoki burchak (`45deg`). Standart — `to bottom`.
4. Rang to'xtash nuqtasi: `linear-gradient(red 0%, yellow 30%, green 100%)` — rang qayerda to'liq bo'lishini aytadi. Ikki rang bir nuqtada bo'lsa — keskin chegara (chiziq).
5. `repeating-linear-gradient` — naqsh takrorlanadi (chiziqlar, ogohlantirish lentasi).
6. `radial-gradient(shakl o'lcham at markaz, ranglar)` — markazdan tashqariga: `circle` yoki `ellipse`, `closest-side`, `farthest-corner` va hokazo.
7. `conic-gradient(from burchak at markaz, ranglar)` — markaz atrofida aylanib o'tish: doiraviy diagramma, rang g'ildiragi.

## Rang kalit so'zlari

```html
<style>
  .k { padding: 10px; margin: 6px 0; font: 15px Arial; }
  .cur { color: #2563eb; border: 3px solid currentColor; }
  .cur:hover { color: #dc2626; }
  .tr { background: linear-gradient(to right, #16a34a, transparent); color: white; }
  .inh { color: #7c3aed; }
  .inh a { color: inherit; }
</style>
<div class="k cur">currentColor — chegara matn rangi bilan bir xil. Ustiga keling: ikkalasi birga qizaradi.</div>
<div class="k tr">transparent — yashildan shaffofga</div>
<div class="k inh">Ota-element binafsha, <a href="#">havola ham inherit bilan binafsha</a></div>
```

* `currentColor` tufayli hover'da faqat `color` o'zgartirildi — chegara ham o'zi o'zgardi;
* `transparent` gradientni sekin «yo'qolib boruvchi» qildi.

## Chiziqli gradient

```html
<style>
  .g { height: 56px; margin: 6px 0; border-radius: 8px; color: white; font: 12px/56px Arial; padding-left: 10px; text-shadow: 0 1px 2px rgba(0, 0, 0, 0.5); }
</style>
<div class="g" style="background: linear-gradient(#3b82f6, #1e3a8a);">standart: tepadan pastga</div>
<div class="g" style="background: linear-gradient(to right, #f97316, #facc15);">to right</div>
<div class="g" style="background: linear-gradient(to bottom right, #ec4899, #8b5cf6);">to bottom right — diagonal</div>
<div class="g" style="background: linear-gradient(45deg, #14b8a6, #0ea5e9);">45deg</div>
<div class="g" style="background: linear-gradient(to right, red, orange, yellow, green, blue, indigo, violet);">ko'p rang — kamalak</div>
```

* burchak: `0deg` — pastdan tepaga, `90deg` — chapdan o'ngga, `180deg` — tepadan pastga (standart);
* ranglar soni cheksiz — ular teng masofada taqsimlanadi.

### To'xtash nuqtalari va takrorlanish

```html
<style>
  .t { height: 50px; margin: 6px 0; border-radius: 8px; font: 12px/50px Arial; padding-left: 10px; }
</style>
<div class="t" style="background: linear-gradient(to right, #22c55e 0%, #22c55e 70%, #e2e8f0 70%);">70% — keskin chegara: progress bar</div>
<div class="t" style="background: linear-gradient(to right, #ef4444 20%, #facc15 50%, #22c55e 80%);">20% / 50% / 80%</div>
<div class="t" style="background: repeating-linear-gradient(45deg, #facc15 0 12px, #0f172a 12px 24px); color: white;">repeating — ogohlantirish lentasi</div>
<div class="t" style="background: repeating-linear-gradient(to bottom, white 0 24px, #e0f2fe 24px 25px);">daftar chiziqlari</div>
```

* `#22c55e 70%, #e2e8f0 70%` — ikki rang bir nuqtada, silliq o'tish yo'q: 70% yashil, qolgani kulrang;
* `#facc15 0 12px` — rang 0 dan 12px gacha; keyingisi 12px dan 24px gacha; `repeating` buni butun blok bo'ylab takrorladi.

## Radial gradient

```html
<style>
  .r { display: inline-block; width: 140px; height: 100px; margin: 6px; border-radius: 8px; font: 11px Arial; vertical-align: top; padding: 4px; box-sizing: border-box; }
</style>
<div class="r" style="background: radial-gradient(#fde047, #f97316);">ellipse (standart)</div>
<div class="r" style="background: radial-gradient(circle, #fde047, #f97316);">circle</div>
<div class="r" style="background: radial-gradient(circle at top left, #a5f3fc, #0e7490);">at top left</div>
<div class="r" style="background: radial-gradient(circle closest-side, #fde047, #f97316 60%, #7c2d12);">closest-side</div>
<div class="r" style="background: radial-gradient(circle at 30% 30%, white 0 6px, #3b82f6 7px, #1e3a8a);">shar</div>
```

* standart shakl — elementga moslashgan ellips, markazi o'rtada;
* `at top left` — markaz chap yuqori burchakda;
* `closest-side` — gradient eng yaqin chetgacha tugaydi; boshqa o'lchamlar: `farthest-side`, `closest-corner`, `farthest-corner` (standart);
* oxirgisi — chap-yuqoridagi oq «yaltirash» bilan 3D shar effekti.

## Konusli gradient

```html
<style>
  .c { display: inline-block; width: 120px; height: 120px; margin: 8px; vertical-align: middle; }
  .gildirak { border-radius: 50%; background: conic-gradient(red, yellow, lime, aqua, blue, magenta, red); }
  .diagramma { border-radius: 50%; background: conic-gradient(#2563eb 0 40%, #f97316 40% 75%, #16a34a 75% 100%); }
  .halqa { border-radius: 50%; background: radial-gradient(white 55%, transparent 56%), conic-gradient(#7c3aed 0 68%, #e2e8f0 68%); }
  .shaxmat { background: repeating-conic-gradient(#0f172a 0 25%, white 0 50%) 0 0 / 30px 30px; }
</style>
<div class="c gildirak"></div>
<div class="c diagramma"></div>
<div class="c halqa"></div>
<div class="c shaxmat"></div>
```

* rang g'ildiragi — ranglar markaz atrofida aylanib o'tdi;
* doiraviy diagramma: ko'k 40%, to'q sariq 35%, yashil 25% — keskin chegaralar bilan;
* halqa diagramma: ustiga oq radial doira qo'yildi (ikki fon qatlami — 34-dars);
* shaxmat taxtasi — `repeating-conic-gradient` va 30px li o'lcham.

## Nima qilish kerak

1. Tugma va bannerlarga yengil gradient bering: bir rangning ochrog'idan to'qrog'iga.
2. Progress bar'ni ikki rangli keskin gradient bilan yasang.
3. Rasm ustidagi matn o'qilishi uchun pastdan tepaga qora-shaffof gradient qo'ying.
4. Oddiy statistikani `conic-gradient` diagramma bilan ko'rsatib ko'ring.
5. Chegara va ikonka ranglarini `currentColor` bilan matnga bog'lang.

## O'zingizni tekshiring

```quiz
? Gradient qaysi xususiyatga beriladi?
- `color`
+ `background-image` (yoki `background`)
- `border-color`
- `gradient`

? `linear-gradient` ning standart yo'nalishi?
- Chapdan o'ngga
+ Tepadan pastga
- Diagonal
- Markazdan tashqariga

? Progress bar'da 60% yashil, qolgani kulrang — keskin chegara bilan?
- `linear-gradient(to right, green, gray)`
+ `linear-gradient(to right, green 60%, gray 60%)`
- `linear-gradient(green 60, gray 40)`
- `radial-gradient(green 60%, gray)`

? Markazdan tashqariga tarqaladigan gradient?
- linear-gradient
+ radial-gradient
- conic-gradient
- repeating-linear-gradient

? Doiraviy (pirog) diagramma uchun qaysi gradient qulay?
- linear-gradient
- radial-gradient
+ conic-gradient
- repeating-radial-gradient

? `border: 2px solid currentColor;` dagi chegara rangi qanday?
- Qora
+ Elementning `color` rangi
- Fon rangi
- Shaffof
```

## Topshiriqlar

### 1. Gradient tugma · Oson

Tugmaga chapdan o'ngga `#06b6d4` dan `#3b82f6` ga gradient fon bering: oq matn, padding 10px 22px, chegarasiz, 8px yumaloq.

```solution html
<style>
  .tugma { background: linear-gradient(to right, #06b6d4, #3b82f6); color: white; padding: 10px 22px; border: none; border-radius: 8px; font-size: 15px; }
</style>
<button class="tugma" type="button">Boshlash</button>
```

### 2. Progress bar · Oson

Kengligi 300px, balandligi 16px, yumaloq progress bar yasang: 65% yashil, qolgani `#e2e8f0` (bitta gradient bilan).

```solution html
<style>
  .progress { width: 300px; height: 16px; border-radius: 999px; background: linear-gradient(to right, #22c55e 65%, #e2e8f0 65%); }
</style>
<div class="progress" role="img" aria-label="65% bajarildi"></div>
```

### 3. Rasm ustidagi gradient qatlam · O'rtacha

`manzara.svg` fonli 220px balandlikdagi karta yasang. Pastki qismida matn o'qilishi uchun ustiga pastdan tepaga `rgba(0,0,0,0.75)` dan `transparent` ga gradient qatlam qo'ying (ikki fon qatlami). Pastda oq sarlavha.

```solution html
<style>
  .karta {
    height: 220px;
    display: flex;
    align-items: flex-end;
    padding: 14px;
    color: white;
    font: bold 20px Arial;
    background: linear-gradient(to top, rgba(0, 0, 0, 0.75), transparent 60%),
                url("/static/img/frontend/manzara.svg") center / cover;
    border-radius: 10px;
  }
</style>
<div class="karta">Chimyon tog'lari</div>
```

### 4. Chiziqli fon · O'rtacha

`repeating-linear-gradient` bilan ikki naqsh yasang: 1) diagonal (45deg) to'q sariq va oq chiziqlar, har biri 10px; 2) gorizontal daftar chiziqlari — har 28px da 1px ko'k chiziq. Har biri 120px balandlikdagi blokda.

```solution html
<style>
  .b { height: 120px; margin-bottom: 10px; }
  .diagonal { background: repeating-linear-gradient(45deg, #fb923c 0 10px, white 10px 20px); }
  .daftar { background: repeating-linear-gradient(to bottom, white 0 27px, #93c5fd 27px 28px); }
</style>
<div class="b diagonal"></div>
<div class="b daftar"></div>
```

### 5. Halqa diagramma · Qiyin

Sinf natijalarini ko'rsatadigan halqa diagramma yasang: 150×150px doira, `conic-gradient` bilan «a'lo» 30% (yashil), «yaxshi» 45% (ko'k), «qoniqarli» 25% (sariq). Markazda oq doira (radial gradient qatlami) bo'lsin va uning ustida «32 o'quvchi» yozuvi (flex bilan markazda). Yonida rangli belgilar bilan izoh (legenda).

```solution html
<style>
  .natija { display: flex; align-items: center; gap: 20px; font-family: Arial; }
  .halqa {
    width: 150px;
    height: 150px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: bold;
    background: radial-gradient(white 52%, transparent 53%),
                conic-gradient(#16a34a 0 30%, #2563eb 30% 75%, #facc15 75% 100%);
  }
  .legenda p { margin: 4px 0; }
  .legenda span { display: inline-block; width: 12px; height: 12px; border-radius: 3px; margin-right: 6px; }
</style>
<div class="natija">
  <div class="halqa">32 o'quvchi</div>
  <div class="legenda">
    <p><span style="background: #16a34a;"></span>A'lo — 30%</p>
    <p><span style="background: #2563eb;"></span>Yaxshi — 45%</p>
    <p><span style="background: #facc15;"></span>Qoniqarli — 25%</p>
  </div>
</div>
```
