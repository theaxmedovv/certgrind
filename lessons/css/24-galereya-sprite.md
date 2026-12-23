---
title: Rasm galereyasi va rasm spritelari
part: komponentlar
summary: Galereya — rasm, izoh va havola; inline-block, float va flex bilan galereya; moslashuvchan galereya (foizlar va flex-wrap); sprite — bir nechta ikonka bitta rasmda; background-position bilan kerakli qismini ko'rsatish; sprite bilan menyu va hover effekti
minutes: 25
w3s: css_image_gallery css_image_sprites
---

Galereya — bir nechta rasmni tartibli ko'rsatish: har birida izoh, bosilganda kattasi ochiladi. Sprite esa teskari g'oya: ko'p kichik ikonkani **bitta** rasm faylga yig'ib, CSS bilan uning kerakli bo'lagini ko'rsatish. Bu sahifa tezroq yuklanishiga yordam beradi — bitta fayl o'nlab fayldan tezroq keladi.

## Qoidalar

1. Galereya elementi: rasm (`img` + `alt`), uning izohi va ko'pincha katta rasmga havola. Mantiqiy teg — `<figure>` va `<figcaption>`.
2. Galereyadagi rasmlar bir xil o'lchamda bo'lsin: kenglik beriladi, balandlik `object-fit: cover` bilan bir xil qilinadi (43-dars).
3. Bir qatorga tizish uchun ota-elementga `display: flex; flex-wrap: wrap; gap: ...;` — eng qulay usul.
4. Moslashuvchan galereya: element kengligi foizda (`25%`, `50%`, `100%`) yoki `flex: 1 1 150px` — ekran torayganda kamroq ustun.
5. Sprite — bitta rasmda bir nechta ikonka. Element o'lchami bitta ikonkaga teng beriladi, fonga sprite qo'yiladi.
6. `background-position: -40px 0;` — fon rasmini 40px chapga suradi, shunda ikkinchi ikonka ko'rinadi. Manfiy qiymat — rasm chapga/tepaga suriladi.
7. Sprite'dagi hover holati: shu ikonkaning boshqa rangli nusxasi pastroqda turadi, `:hover` da `background-position` ning ikkinchi qiymati o'zgaradi.

## Galereya

```html
<style>
  .galereya { display: flex; flex-wrap: wrap; gap: 12px; font-family: Arial; }
  .galereya figure { margin: 0; width: 160px; border: 1px solid #e2e8f0; border-radius: 8px; overflow: hidden; background: white; }
  .galereya img { display: block; width: 100%; height: 110px; object-fit: cover; }
  .galereya figure:hover { border-color: #2563eb; box-shadow: 0 4px 10px rgba(0, 0, 0, 0.12); }
  .galereya figcaption { padding: 8px; font-size: 14px; text-align: center; }
  .galereya a { color: inherit; text-decoration: none; }
</style>
<div class="galereya">
  <figure><a href="/static/img/frontend/manzara.svg"><img src="/static/img/frontend/manzara.svg" alt="Tog'lar"></a><figcaption>Tog'lar</figcaption></figure>
  <figure><a href="/static/img/frontend/olma.svg"><img src="/static/img/frontend/olma.svg" alt="Olma"></a><figcaption>Olma</figcaption></figure>
  <figure><a href="/static/img/frontend/mushuk.svg"><img src="/static/img/frontend/mushuk.svg" alt="Mushuk"></a><figcaption>Mushuk</figcaption></figure>
  <figure><a href="/static/img/frontend/avatar.svg"><img src="/static/img/frontend/avatar.svg" alt="Avatar"></a><figcaption>Avatar</figcaption></figure>
</div>
```

* `flex-wrap: wrap` — sig'magan rasmlar keyingi qatorga o'tadi, `gap: 12px` — orasidagi masofa;
* `object-fit: cover` — rasmlar har xil nisbatda bo'lsa ham, hammasi 110px balandlikda, cho'zilmasdan kesiladi;
* rasm havola ichida — bosilsa katta nusxasi ochiladi.

## Moslashuvchan galereya

Natija oynasini toraytirib ko'ring:

```html
<style>
  * { box-sizing: border-box; }
  .rg { display: flex; flex-wrap: wrap; }
  .rg .el { width: 25%; padding: 4px; }
  .rg img { display: block; width: 100%; height: 90px; object-fit: cover; border-radius: 6px; }
  @media (max-width: 600px) { .rg .el { width: 50%; } }
  @media (max-width: 360px) { .rg .el { width: 100%; } }
</style>
<div class="rg">
  <div class="el"><img src="/static/img/frontend/manzara.svg" alt="Tog'lar"></div>
  <div class="el"><img src="/static/img/frontend/olma.svg" alt="Olma"></div>
  <div class="el"><img src="/static/img/frontend/mushuk.svg" alt="Mushuk"></div>
  <div class="el"><img src="/static/img/frontend/avatar.svg" alt="Avatar"></div>
</div>
```

* keng oynada 4 ustun (har biri 25%);
* 600px dan tor bo'lsa 2 ustun, 360px dan tor bo'lsa 1 ustun;
* `@media` — ekran o'lchamiga qarab qoida berish (48-darsda batafsil).

## Rasm spritelari

Quyidagi sprite rasmi 160×80px: tepada 4 ta kulrang, pastda shu 4 ikonkaning rangli nusxasi, har biri 40×40px.

```html
<style>
  .butun { border: 1px dashed #94a3b8; }
</style>
<img class="butun" src="/static/img/frontend/sprite.svg" alt="Sprite rasmi: 8 ta ikonka">
```

| Ikonka | Gorizontal joyi | `background-position` (kulrang / rangli) |
|---|---|---|
| Uy | 0 | `0 0` / `0 -40px` |
| Yulduz | 40px | `-40px 0` / `-40px -40px` |
| Yurak | 80px | `-80px 0` / `-80px -40px` |
| Qo'ng'iroq | 120px | `-120px 0` / `-120px -40px` |

```html
<style>
  .ik { display: inline-block; width: 40px; height: 40px; background: url("/static/img/frontend/sprite.svg") no-repeat; margin: 4px; }
  .uy { background-position: 0 0; }
  .yulduz { background-position: -40px 0; }
  .yurak { background-position: -80px -40px; }
  .qongiroq { background-position: -120px -40px; }
</style>
<span class="ik uy" role="img" aria-label="Uy"></span>
<span class="ik yulduz" role="img" aria-label="Yulduz"></span>
<span class="ik yurak" role="img" aria-label="Yurak"></span>
<span class="ik qongiroq" role="img" aria-label="Qo'ng'iroq"></span>
```

* har `span` aynan 40×40px — bitta ikonkacha «oyna»;
* `background-position: -80px -40px` — sprite rasmini 80px chapga va 40px tepaga surdi: oynada ikkinchi qatordagi uchinchi ikonka (rangli yurak) qoldi;
* rasm `img` emas, fon bo'lgani uchun ma'noni `role="img"` va `aria-label` bilan berdik.

### Sprite bilan menyu va hover

```html
<style>
  .sm { list-style: none; margin: 0; padding: 0; display: flex; gap: 8px; font-family: Arial; }
  .sm a { display: flex; align-items: center; gap: 8px; padding: 6px 12px 6px 6px; color: #475569; text-decoration: none; border-radius: 8px; }
  .sm a::before { content: ""; width: 40px; height: 40px; background: url("/static/img/frontend/sprite.svg") no-repeat; }
  .sm .uy::before { background-position: 0 0; }
  .sm .yulduz::before { background-position: -40px 0; }
  .sm .yurak::before { background-position: -80px 0; }
  .sm .uy:hover::before { background-position: 0 -40px; }
  .sm .yulduz:hover::before { background-position: -40px -40px; }
  .sm .yurak:hover::before { background-position: -80px -40px; }
  .sm a:hover { background: #f1f5f9; color: #0f172a; }
</style>
<ul class="sm">
  <li><a class="uy" href="#">Uy</a></li>
  <li><a class="yulduz" href="#">Sevimlilar</a></li>
  <li><a class="yurak" href="#">Yoqtirganlar</a></li>
</ul>
```

Sichqoncha havola ustiga kelganda faqat `background-position` ning ikkinchi qiymati `0` dan `-40px` ga o'zgaradi — kulrang ikonka o'rnida o'sha ikonkaning rangli nusxasi chiqadi. Yangi rasm yuklanmaydi, shuning uchun almashish bir zumda bo'ladi.

## Nima qilish kerak

1. Galereyada har rasmga ma'noli `alt` va izoh yozing.
2. Rasmlarni bir xil o'lchamga keltirish uchun `height` va `object-fit: cover` ishlating.
3. Galereyani `flex-wrap: wrap` va `gap` bilan quring, keyin tor ekranda tekshiring.
4. Sprite bilan ishlashda avval jadval tuzing: har ikonka sprite'ning qaysi joyida (x, y).
5. Fon sifatida qo'yilgan ma'noli ikonkalarga `role="img"` va `aria-label` qo'shing.

## O'zingizni tekshiring

```quiz
? Sprite nima uchun ishlatiladi?
- Rasmlarni kattalashtirish uchun
+ Ko'p kichik rasmni bitta faylga yig'ib, yuklanishni tezlashtirish uchun
- Rasmga animatsiya berish uchun
- Rasmni shaffof qilish uchun

? Sprite'da ikonkalar 30px li. Uchinchi ikonkani (birinchi qatorda) ko'rsatish uchun?
- `background-position: 60px 0;`
+ `background-position: -60px 0;`
- `background-position: -90px 0;`
- `background-position: 0 -60px;`

? Galereyadagi har xil nisbatdagi rasmlarni cho'zmasdan bir xil balandlikda ko'rsatish uchun?
- `height: auto;`
+ `height` va `object-fit: cover;`
- `width: auto;`
- `background-size: 100%;`

? Rasm va uning izohi uchun mantiqiy HTML teglari?
- `<div>` va `<span>`
+ `<figure>` va `<figcaption>`
- `<picture>` va `<p>`
- `<img>` va `<title>`

? Flex galereyada rasmlar sig'masa keyingi qatorga o'tishi uchun?
- `flex-direction: column;`
+ `flex-wrap: wrap;`
- `overflow: auto;`
- `display: inline;`
```

## Topshiriqlar

### 1. Uch rasmli galereya · Oson

`figure`/`figcaption` bilan uchta rasmdan iborat galereya yasang: har biri 150px kenglikda, izohi markazda, rasmlar flex qatorda, orasida 10px.

```solution html
<style>
  .g { display: flex; gap: 10px; }
  .g figure { margin: 0; width: 150px; }
  .g img { width: 100%; }
  .g figcaption { text-align: center; }
</style>
<div class="g">
  <figure><img src="/static/img/frontend/olma.svg" alt="Olma"><figcaption>Olma</figcaption></figure>
  <figure><img src="/static/img/frontend/mushuk.svg" alt="Mushuk"><figcaption>Mushuk</figcaption></figure>
  <figure><img src="/static/img/frontend/manzara.svg" alt="Tog'lar"><figcaption>Tog'lar</figcaption></figure>
</div>
```

### 2. Bitta sprite ikonka · Oson

`sprite.svg` dan foydalanib, 40×40px li `span` da rangli yulduzni (ikkinchi qator, ikkinchi ikonka) ko'rsating.

```solution html
<style>
  .yulduz {
    display: inline-block;
    width: 40px;
    height: 40px;
    background: url("/static/img/frontend/sprite.svg") no-repeat -40px -40px;
  }
</style>
<span class="yulduz" role="img" aria-label="Yulduz"></span>
```

### 3. Bir xil o'lchamdagi kartalar · O'rtacha

To'rtta rasmli karta yasang: har biri 140px kenglikda, rasm balandligi 100px (`object-fit: cover`), oq fon, 1px chegara, 8px yumaloq burchak, hover'da soya. Kartalar sig'masa keyingi qatorga o'tsin.

```solution html
<style>
  .kartalar { display: flex; flex-wrap: wrap; gap: 10px; }
  .karta { width: 140px; border: 1px solid #e2e8f0; border-radius: 8px; overflow: hidden; background: white; }
  .karta img { display: block; width: 100%; height: 100px; object-fit: cover; }
  .karta p { margin: 0; padding: 6px; text-align: center; }
  .karta:hover { box-shadow: 0 4px 10px rgba(0, 0, 0, 0.15); }
</style>
<div class="kartalar">
  <div class="karta"><img src="/static/img/frontend/manzara.svg" alt="Tog'lar"><p>Tog'lar</p></div>
  <div class="karta"><img src="/static/img/frontend/olma.svg" alt="Olma"><p>Olma</p></div>
  <div class="karta"><img src="/static/img/frontend/mushuk.svg" alt="Mushuk"><p>Mushuk</p></div>
  <div class="karta"><img src="/static/img/frontend/avatar.svg" alt="Avatar"><p>Avatar</p></div>
</div>
```

### 4. Hover'da rang o'zgaradigan ikonkalar · O'rtacha

Sprite'dagi to'rtala ikonkani kulrang holatda yonma-yon chiqaring (`a` teglari, 40×40px). Har biri sichqoncha ustiga kelganda rangli nusxasiga almashsin. Har havolada `aria-label` bo'lsin.

```solution html
<style>
  .ik { display: inline-block; width: 40px; height: 40px; margin: 4px; background: url("/static/img/frontend/sprite.svg") no-repeat; }
  .uy { background-position: 0 0; }
  .yulduz { background-position: -40px 0; }
  .yurak { background-position: -80px 0; }
  .qongiroq { background-position: -120px 0; }
  .uy:hover { background-position: 0 -40px; }
  .yulduz:hover { background-position: -40px -40px; }
  .yurak:hover { background-position: -80px -40px; }
  .qongiroq:hover { background-position: -120px -40px; }
</style>
<a class="ik uy" href="#" aria-label="Bosh sahifa"></a>
<a class="ik yulduz" href="#" aria-label="Sevimlilar"></a>
<a class="ik yurak" href="#" aria-label="Yoqtirganlar"></a>
<a class="ik qongiroq" href="#" aria-label="Bildirishnomalar"></a>
```

### 5. Moslashuvchan galereya · Qiyin

6 ta rasmli galereya yasang: keng ekranda 3 ustun, 500px dan tor ekranda 2 ustun, 320px dan torda 1 ustun (`@media` bilan). Har element `figure`: rasm 120px balandlikda kesilgan, ostida izoh. Elementlar orasida 8px, `box-sizing: border-box`. Hover'da rasm biroz xiralashsin (`opacity: 0.8`).

```solution html
<style>
  * { box-sizing: border-box; }
  .rg { display: flex; flex-wrap: wrap; margin: -4px; font-family: Arial; }
  .rg figure { width: 33.33%; margin: 0; padding: 4px; }
  .rg img { display: block; width: 100%; height: 120px; object-fit: cover; border-radius: 6px; }
  .rg img:hover { opacity: 0.8; }
  .rg figcaption { padding: 4px 0; font-size: 13px; text-align: center; }
  @media (max-width: 500px) { .rg figure { width: 50%; } }
  @media (max-width: 320px) { .rg figure { width: 100%; } }
</style>
<div class="rg">
  <figure><img src="/static/img/frontend/manzara.svg" alt="Tog'lar"><figcaption>Tog'lar</figcaption></figure>
  <figure><img src="/static/img/frontend/olma.svg" alt="Olma"><figcaption>Olma</figcaption></figure>
  <figure><img src="/static/img/frontend/mushuk.svg" alt="Mushuk"><figcaption>Mushuk</figcaption></figure>
  <figure><img src="/static/img/frontend/avatar.svg" alt="Avatar"><figcaption>Avatar</figcaption></figure>
  <figure><img src="/static/img/frontend/manzara.svg" alt="Tog'lar — kechqurun"><figcaption>Kechqurun</figcaption></figure>
  <figure><img src="/static/img/frontend/olma.svg" alt="Qizil olma"><figcaption>Qizil olma</figcaption></figure>
</div>
```
