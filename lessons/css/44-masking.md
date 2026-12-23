---
title: CSS masking — rasm, gradient va SVG niqoblar
part: advanced
summary: Niqob (mask) nima va clip-path dan farqi; mask-image (rasm yoki gradient), -webkit- prefiksi; niqobda shaffoflik qanday ishlaydi; mask-size, mask-repeat, mask-position; chiziqli va radial gradient niqoblar (asta yo'qolish, spot effekt); SVG <mask> elementi bilan niqob
minutes: 25
w3s: css3_masking css3_masking_gradients css3_masking_svg
---

Niqob (mask) — elementning qaysi qismi ko'rinishini belgilaydigan «trafaret». 43-darsdagi `clip-path` elementni keskin chiziq bo'yicha kesardi: qism yo ko'rinadi, yo yo'q. Niqob esa **yarim ko'rinish**ga ham ruxsat beradi: rasm asta-sekin yo'qolib borishi, matn chetlari xiralashishi, rasm ikonka shaklida ko'rinishi mumkin.

## Qoidalar

1. `mask-image: url(niqob.svg);` yoki `mask-image: linear-gradient(...);` — niqob rasmi yoki gradienti.
2. Niqobning **shaffof bo'lmagan** joylarida element ko'rinadi, **shaffof** joylarida yashirinadi, yarim shaffof joylarida yarim ko'rinadi. Niqobning rangi ahamiyatsiz — faqat shaffofligi muhim.
3. Ko'p brauzerlar uchun prefiksli nusxasini ham yozing: `-webkit-mask-image: ...;`.
4. `mask-size` (`contain`, `cover`, px), `mask-repeat` (`no-repeat`), `mask-position` (`center`) — xuddi `background-*` xususiyatlari kabi ishlaydi (34-dars).
5. Gradient niqob: `linear-gradient(black, transparent)` — tepasi ko'rinadi, pasti asta yo'qoladi; `radial-gradient(circle, black 40%, transparent 70%)` — markaz ko'rinadi, chetlar yo'qoladi.
6. SVG niqob: `<svg>` ichida `<mask id="...">` elementi; unda **oq** — ko'rinadi, **qora** — yashirinadi, kulrang — yarim ko'rinadi. Niqob SVG ichidagi elementga `mask="url(#id)"` atributi bilan beriladi.
7. Niqob element maketini o'zgartirmaydi: yashirin qism ham o'z joyini egallab turadi.

## Gradient niqoblar

```html
<style>
  .n { display: inline-block; width: 170px; height: 120px; margin: 6px; object-fit: cover; vertical-align: top; }
  .past { -webkit-mask-image: linear-gradient(black 40%, transparent); mask-image: linear-gradient(black 40%, transparent); }
  .yon { -webkit-mask-image: linear-gradient(to right, transparent, black 30%, black 70%, transparent);
         mask-image: linear-gradient(to right, transparent, black 30%, black 70%, transparent); }
  .spot { -webkit-mask-image: radial-gradient(circle, black 35%, transparent 70%); mask-image: radial-gradient(circle, black 35%, transparent 70%); }
  .chiziq { -webkit-mask-image: repeating-linear-gradient(90deg, black 0 12px, transparent 12px 18px);
            mask-image: repeating-linear-gradient(90deg, black 0 12px, transparent 12px 18px); }
</style>
<img class="n" src="/static/img/frontend/manzara.svg" alt="Asl rasm">
<img class="n past" src="/static/img/frontend/manzara.svg" alt="Pastga qarab yo'qoladi">
<img class="n yon" src="/static/img/frontend/manzara.svg" alt="Ikki yondan yo'qoladi">
<img class="n spot" src="/static/img/frontend/manzara.svg" alt="Markazdagi nur">
<img class="n chiziq" src="/static/img/frontend/manzara.svg" alt="Chiziqli niqob">
```

* `linear-gradient(black 40%, transparent)` — yuqori 40% to'liq ko'rinadi, keyin pastga qarab shaffoflashadi;
* ikki yondan yo'qolish — chetlarda `transparent`, o'rtada `black`;
* radial niqob — fonar nuri kabi: markaz ko'rinadi, chetlar qorong'ilik ichida yo'qoladi;
* takrorlanuvchi gradient — rasm «jalyuzi» ortidan ko'rinayotgandek.

`black` o'rniga istalgan shaffof bo'lmagan rang (`red`, `white`) yozish mumkin — natija bir xil.

### Uzun matnni asta yashirish

```html
<style>
  .matn { width: 300px; height: 96px; overflow: hidden; font: 14px/1.6 Arial;
          -webkit-mask-image: linear-gradient(black 50%, transparent); mask-image: linear-gradient(black 50%, transparent); }
</style>
<div class="matn">CSS niqoblari matnga ham beriladi. Bu blok uzun maqolaning qisqa ko'rinishi: matn pastga qarab asta-sekin yo'qolib boradi va o'quvchi davomi borligini tushunadi. Odatda ostiga «Batafsil o'qish» tugmasi qo'yiladi. Bu usul fon rangiga bog'liq emas — gradient qatlamidan farqli, istalgan fonda ishlaydi.</div>
<a href="#">Batafsil o'qish →</a>
```

Oldingi darslardagi «ustiga oq gradient qo'yish» usulidan farqi: niqob fon rangini bilishi shart emas, rangli yoki rasmli fonda ham to'g'ri ishlaydi.

## Rasm niqob

Niqob sifatida shaffof fonli rasm (PNG yoki SVG) ishlatilsa, element shu rasm shaklida ko'rinadi:

```html
<style>
  .r { display: inline-block; width: 140px; height: 140px; margin: 8px; vertical-align: middle; }
  .olma-shakl { background: url("/static/img/frontend/manzara.svg") center / cover;
                -webkit-mask-image: url("/static/img/frontend/olma.svg"); mask-image: url("/static/img/frontend/olma.svg");
                -webkit-mask-size: contain; mask-size: contain; -webkit-mask-repeat: no-repeat; mask-repeat: no-repeat;
                -webkit-mask-position: center; mask-position: center; }
  .gradient-olma { background: linear-gradient(135deg, #f97316, #db2777, #7c3aed);
                   -webkit-mask: url("/static/img/frontend/olma.svg") center / contain no-repeat;
                   mask: url("/static/img/frontend/olma.svg") center / contain no-repeat; }
  .gradient-olma:hover { background: linear-gradient(135deg, #22c55e, #0ea5e9); }
</style>
<div class="r olma-shakl" role="img" aria-label="Olma shaklidagi manzara"></div>
<div class="r gradient-olma" role="img" aria-label="Gradient olma"></div>
```

* birinchi blok — manzara fon rasmi olma shaklida kesildi (olma rasmining shaffof bo'lmagan qismi ko'rinadi);
* ikkinchisi — gradient fon olma shaklida: ikonkaning rangini CSS bilan istalgancha o'zgartirish mumkin (hover'da yashilga o'tadi);
* `mask` — qisqa yozuv: `mask: rasm joy / o'lcham takror;`, xuddi `background` kabi.

## SVG niqob

```html
<svg width="320" height="180" viewBox="0 0 320 180" role="img" aria-label="SVG niqobli manzara">
  <defs>
    <mask id="niqob1">
      <rect x="0" y="0" width="320" height="180" fill="black" />
      <circle cx="90" cy="90" r="70" fill="white" />
      <rect x="180" y="30" width="120" height="120" rx="20" fill="#808080" />
    </mask>
    <linearGradient id="grad1" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="white" />
      <stop offset="1" stop-color="black" />
    </linearGradient>
    <mask id="niqob2">
      <rect x="0" y="0" width="320" height="180" fill="url(#grad1)" />
    </mask>
  </defs>
  <image href="/static/img/frontend/manzara.svg" x="0" y="0" width="320" height="180" preserveAspectRatio="xMidYMid slice" mask="url(#niqob1)" />
</svg>
<svg width="320" height="120" viewBox="0 0 320 120" role="img" aria-label="Gradient niqobli matn">
  <text x="10" y="80" font-family="Arial" font-size="64" font-weight="bold" fill="#2563eb" mask="url(#niqob2)">NIQOB</text>
</svg>
```

* `<mask id="niqob1">` ichida: qora fon (hammasi yashirin), oq doira (to'liq ko'rinadi) va kulrang (`#808080`) kvadrat (yarim ko'rinadi);
* `<image ... mask="url(#niqob1)">` — rasm shu niqob orqali chizildi: chapda doira ichida aniq, o'ngda kvadrat ichida xira;
* ikkinchi SVG'da niqob — oqdan qoraga gradient: «NIQOB» so'zi chapdan o'ngga qarab yo'qolib boradi.

SVG ichidagi niqobni CSS orqali HTML elementga ham berish mumkin: `mask-image: url(#niqob1);` — lekin bu hamma brauzerda bir xil ishlamaydi, shuning uchun HTML elementlar uchun rasm va gradient niqoblari ishonchliroq.

## Nima qilish kerak

1. Niqob yozganda har doim ikki qator yozing: `-webkit-mask-image` va `mask-image`.
2. Rasm chetlarini fonga «eritish» uchun gradient niqobdan foydalaning.
3. Bir rangli ikonkalarni niqob qilib, rangini `background` bilan boshqaring — hover'da rang o'zgartirish oson bo'ladi.
4. SVG `<mask>` da oq — ko'rinadi, qora — yashirinadi, degan qoidani eslab qoling.
5. Niqob ishlamasa, `mask-size` va `mask-repeat` ni tekshiring — standartda niqob rasm takrorlanadi.

## O'zingizni tekshiring

```quiz
? CSS niqobida element qaysi joylarda ko'rinadi?
- Niqobning oq joylarida
+ Niqobning shaffof bo'lmagan joylarida
- Niqobning shaffof joylarida
- Hamma joyda

? `mask-image: linear-gradient(black, transparent);` natijasi?
+ Element tepada ko'rinadi, pastga qarab asta yo'qoladi
- Element pastda ko'rinadi, tepaga qarab yo'qoladi
- Element qora rangga bo'yaladi
- Element butunlay yashirinadi

? SVG `<mask>` ichida qaysi rang elementni to'liq ko'rsatadi?
- Qora
+ Oq
- Kulrang
- Shaffof

? `clip-path` va niqobning asosiy farqi?
- `clip-path` faqat rasmlarda ishlaydi
+ Niqob yarim shaffoflikka (asta yo'qolishga) ruxsat beradi, `clip-path` keskin kesadi
- Niqob maketni o'zgartiradi
- Farqi yo'q

? Niqob rasmi takrorlanmasligi uchun?
- `mask-size: none;`
+ `mask-repeat: no-repeat;`
- `mask-position: once;`
- `mask-image: single;`
```

## Topshiriqlar

### 1. Pastga yo'qoluvchi rasm · Oson

`manzara.svg` rasmini 260px kenglikda ko'rsating va unga pastga qarab yo'qoladigan gradient niqob bering (`black 50%` dan `transparent` ga). Prefiksli qatorni ham yozing.

```solution html
<style>
  img { width: 260px; -webkit-mask-image: linear-gradient(black 50%, transparent); mask-image: linear-gradient(black 50%, transparent); }
</style>
<img src="/static/img/frontend/manzara.svg" alt="Tog' manzarasi">
```

### 2. Fonar effekti · Oson

Rasmga radial niqob bering: markazdan 30% gacha to'liq ko'rinsin, 60% dan keyin butunlay yo'qolsin.

```solution html
<style>
  img { width: 260px; height: 180px; object-fit: cover; -webkit-mask-image: radial-gradient(circle, black 30%, transparent 60%); mask-image: radial-gradient(circle, black 30%, transparent 60%); }
</style>
<img src="/static/img/frontend/manzara.svg" alt="Fonar nuri ostidagi manzara">
```

### 3. Gorizontal lenta · O'rtacha

Yonma-yon turgan beshta rangli «teg» qatoriga (`display: flex`, `overflow: hidden`, kengligi 300px) ikki yondan yo'qoladigan niqob bering: chapda 0–15% va o'ngda 85–100% oraliqda shaffoflashsin.

```solution html
<style>
  .lenta { display: flex; gap: 8px; width: 300px; overflow: hidden; padding: 6px 0;
           -webkit-mask-image: linear-gradient(to right, transparent, black 15%, black 85%, transparent);
           mask-image: linear-gradient(to right, transparent, black 15%, black 85%, transparent); }
  .lenta span { flex: none; padding: 6px 14px; border-radius: 999px; background: #e0e7ff; color: #3730a3; font: 14px Arial; }
</style>
<div class="lenta">
  <span>HTML</span><span>CSS</span><span>Flexbox</span><span>Grid</span><span>Animatsiya</span><span>Python</span>
</div>
```

### 4. Rangli ikonka · O'rtacha

`olma.svg` ni niqob qilib, 80×80px blokni olma shaklida ko'rsating: fon rangi `#16a34a`, hover'da `#dc2626`, rang `transition` bilan silliq o'zgarsin. `mask` qisqa yozuvini ishlating.

```solution html
<style>
  .ikonka { width: 80px; height: 80px; background: #16a34a; transition: background-color 0.3s;
            -webkit-mask: url("/static/img/frontend/olma.svg") center / contain no-repeat;
            mask: url("/static/img/frontend/olma.svg") center / contain no-repeat; }
  .ikonka:hover { background: #dc2626; }
</style>
<div class="ikonka" role="img" aria-label="Olma ikonkasi"></div>
```

### 5. SVG niqobli kadr · Qiyin

SVG ichida `manzara.svg` rasmini (360×200) uchta niqob qismi orqali ko'rsating: chapda oq doira (r=60), o'rtada oq yulduz (`<polygon>`), o'ngda kulrang (`#999999`) yumaloq kvadrat. Niqob foni qora. Ostiga ikkinchi SVG'da «KADR» so'zini chapdan o'ngga yo'qoladigan gradient niqob bilan yozing.

```solution html
<svg width="360" height="200" viewBox="0 0 360 200" role="img" aria-label="Uch shakl ichidagi manzara">
  <defs>
    <mask id="uch">
      <rect width="360" height="200" fill="black" />
      <circle cx="70" cy="100" r="60" fill="white" />
      <polygon points="180,40 196,84 242,84 205,111 219,155 180,128 141,155 155,111 118,84 164,84" fill="white" />
      <rect x="250" y="45" width="100" height="110" rx="18" fill="#999999" />
    </mask>
    <linearGradient id="yoq" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="white" />
      <stop offset="1" stop-color="black" />
    </linearGradient>
    <mask id="matn-niqob">
      <rect width="360" height="100" fill="url(#yoq)" />
    </mask>
  </defs>
  <image href="/static/img/frontend/manzara.svg" width="360" height="200" preserveAspectRatio="xMidYMid slice" mask="url(#uch)" />
</svg>
<svg width="360" height="100" viewBox="0 0 360 100" role="img" aria-label="KADR">
  <text x="10" y="75" font-family="Arial" font-size="70" font-weight="bold" fill="#7c3aed" mask="url(#matn-niqob)">KADR</text>
</svg>
```
