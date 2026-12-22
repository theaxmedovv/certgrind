---
title: Ranglar, fon va o'lchov birliklari
part: css-asoslari
summary: Rang nomlari, HEX, rgb va hsl, shaffoflik, kontrast, fon rasmi va gradient, px, %, em, rem, vw, CSS o'zgaruvchilari
minutes: 30
---

Rang — dizaynning yarmi. To'g'ri tanlangan ranglar sahifani chiroyli va o'qishga oson qiladi, noto'g'risi esa ko'zni charchatadi. Bu darsda CSS'da rangni yozishning to'rt usulini, fon rasmlari va gradientlarni, shuningdek, o'lchamlarni qanday birliklarda yozishni o'rganamiz.

## Qoidalar

1. Rang to'rt xil yoziladi: nom (`tomato`), HEX (`#ff6347`), `rgb(255 99 71)` va `hsl(9 100% 64%)` — natija bir xil.
2. Shaffof rang: `rgb(0 0 0 / 50%)`. `opacity` esa **butun elementni** — matni va bolalari bilan birga — shaffof qiladi.
3. Matn va fon orasida kontrast yetarli bo'lsin: och fonda to'q matn yoki aksincha.
4. Saytga 2–3 ta asosiy rangdan iborat **palitra** tanlang va ularni CSS o'zgaruvchilarida saqlang: `--asosiy: #4f46e5;`.
5. Fon rasmi `background-image: url("manzil")` bilan qo'yiladi; butun joyni to'ldirishi uchun `background-size: cover`.
6. Gradient — bu rasm: u `background-image` (yoki qisqa `background`) ga yoziladi, `background-color` ga emas.
7. `px` — aniq o'lcham; `%` — ota elementga nisbatan; `rem` — sahifaning asosiy shriftiga nisbatan (odatda 1rem = 16px); `em` — joriy elementning shriftiga nisbatan; `vw` / `vh` — ekran kengligi / balandligining 1 foizi.
8. Shrift o'lchamlarini `rem` da, kengliklarni `%` yoki `max-width` bilan bering — sahifa turli ekranlarga moslashadi.

## Rangni yozishning to'rt usuli

```html
<style>
  p { padding: 10px; color: white; font-family: Arial, sans-serif; }
  .nom { background-color: tomato; }
  .hex { background-color: #ff6347; }
  .rgb { background-color: rgb(255 99 71); }
  .hsl { background-color: hsl(9 100% 64%); }
</style>
<p class="nom">tomato — rang nomi</p>
<p class="hex">#ff6347 — HEX</p>
<p class="rgb">rgb(255 99 71) — qizil, yashil, ko'k</p>
<p class="hsl">hsl(9 100% 64%) — tus, to'yinganlik, yorug'lik</p>
```

| Usul | Qanday ishlaydi |
|---|---|
| Nom | 140 dan ortiq tayyor nom: `red`, `navy`, `gold`, `tomato`, `rebeccapurple`… Tez, lekin tanlov cheklangan |
| HEX | `#RRGGBB`: qizil, yashil, ko'k ulushi 16 lik sanoqda, `00` dan `ff` gacha. `#000` — qora, `#fff` — oq (qisqa shakl) |
| `rgb()` | Uch son 0 dan 255 gacha: `rgb(255 0 0)` — qizil, `rgb(0 0 0)` — qora |
| `hsl()` | Tus (rang doirasidagi burchak 0–360), to'yinganlik (%), yorug'lik (%). Bir rangning och va to'q variantlarini olish oson |

!!! tip "Rangni qayerdan olish mumkin?"
    VS Code'da rang qiymati yonidagi kichik kvadratni bosing — rang tanlagich ochiladi. Tayyor palitralarni [coolors.co](https://coolors.co) saytida topish mumkin. DevTools'da ham rang ustiga bosib, uni almashtirish mumkin.

`hsl` ning qulayligi: tus o'zgarmasdan, faqat yorug'likni o'zgartirib, bitta rangning butun «oilasini» olish mumkin:

```html
<style>
  div { padding: 8px; font-family: Arial, sans-serif; }
</style>
<div style="background-color: hsl(250 80% 90%);">hsl(250 80% 90%) — juda och</div>
<div style="background-color: hsl(250 80% 75%);">hsl(250 80% 75%)</div>
<div style="background-color: hsl(250 80% 60%); color: white;">hsl(250 80% 60%) — asosiy</div>
<div style="background-color: hsl(250 80% 40%); color: white;">hsl(250 80% 40%)</div>
<div style="background-color: hsl(250 80% 25%); color: white;">hsl(250 80% 25%) — juda to'q</div>
```

## Shaffoflik

```html
<style>
  .fon { background-image: url("/static/img/frontend/manzara.svg"); background-size: cover; padding: 16px; }
  .yarim { background-color: rgb(255 255 255 / 60%); padding: 10px; margin-bottom: 10px; }
  .opacity { background-color: white; opacity: 0.6; padding: 10px; }
</style>
<div class="fon">
  <p class="yarim">rgb(... / 60%) — faqat fon shaffof, matn aniq</p>
  <p class="opacity">opacity: 0.6 — fon ham, matn ham shaffof</p>
</div>
```

* `rgb(255 255 255 / 60%)` — oq rang 60% ko'rinadigan;
* `opacity: 0.6` — butun element 60% ko'rinadigan (0 — butunlay ko'rinmas, 1 — to'liq).

## Kontrast

Chiroyli rang hali o'qiladigan rang degani emas. Quyidagi ikki blokni solishtiring:

```html
<style>
  .yomon { background-color: #ffeb3b; color: #fff59d; padding: 10px; }
  .yaxshi { background-color: #ffeb3b; color: #3e2723; padding: 10px; }
</style>
<p class="yomon">Sariq fonda och sariq matn — o'qish qiyin</p>
<p class="yaxshi">Sariq fonda to'q jigarrang matn — yaxshi o'qiladi</p>
```

DevTools'da rang tanlagichni ochsangiz, **Contrast ratio** ko'rsatiladi: oddiy matn uchun u kamida 4.5 bo'lishi tavsiya etiladi.

## Fon rasmi

```html
<style>
  .banner {
    background-image: url("/static/img/frontend/manzara.svg");
    background-size: cover;
    background-position: center;
    height: 160px;
    color: white;
    font: bold 28px Arial, sans-serif;
    padding: 16px;
  }
  .naqsh {
    background-image: url("/static/img/frontend/olma.svg");
    background-size: 40px;
    background-repeat: repeat;
    height: 80px;
  }
</style>
<div class="banner">Tog'larga sayohat</div>
<div class="naqsh"></div>
```

| Xususiyat | Qiymatlar |
|---|---|
| `background-image` | `url("rasm.jpg")` yoki gradient |
| `background-size` | `cover` — to'liq qoplaydi (chetlari kesilishi mumkin), `contain` — to'liq sig'adi, `40px` — aniq o'lcham |
| `background-repeat` | `repeat` (standart), `no-repeat`, `repeat-x` |
| `background-position` | `center`, `top`, `left bottom`… |

## Gradientlar

Gradient — bir rangdan boshqasiga silliq o'tish. Brauzer uni rasm sifatida chizadi:

```html
<style>
  div { height: 60px; margin-bottom: 8px; color: white; font: bold 18px Arial, sans-serif; padding: 8px; }
  .chiziqli { background: linear-gradient(to right, #6366f1, #ec4899); }
  .burchak { background: linear-gradient(135deg, #22c55e, #0ea5e9, #6366f1); }
  .doira { background: radial-gradient(circle, gold, darkorange); }
</style>
<div class="chiziqli">to right: chapdan o'ngga</div>
<div class="burchak">135deg: qiya, uch rang</div>
<div class="doira">radial: markazdan chetga</div>
```

## O'lchov birliklari

| Birlik | Nimaga nisbatan | Qachon ishlatiladi |
|---|---|---|
| `px` | Aniq piksel | Chegara qalinligi, kichik bo'shliqlar |
| `%` | Ota elementning o'lchamiga | Kengliklar: `width: 50%` |
| `rem` | Sahifaning asosiy shrifti (`html`, odatda 16px) | Shrift o'lchami, bo'shliqlar |
| `em` | Elementning o'z shrifti | Tugma ichidagi bo'shliq shriftga mos o'ssin |
| `vw` / `vh` | Ekran kengligi / balandligining 1% | To'liq ekranli bloklar |

```html
<style>
  html { font-size: 16px; }
  .ota { width: 300px; background-color: #e0e7ff; padding: 8px; font-family: Arial, sans-serif; }
  .yarim { width: 50%; background-color: #a5b4fc; }
  .rem { font-size: 1.5rem; }
  .tugma { font-size: 20px; padding: 0.5em 1em; background-color: #6366f1; color: white; border: 0; }
</style>
<div class="ota">
  <div class="yarim">50% — otaning yarmi (150px)</div>
  <p class="rem">1.5rem = 24px</p>
  <button class="tugma">padding: 0.5em = 10px</button>
</div>
```

`html { font-size: 16px; }` ni `20px` ga o'zgartiring: `rem` dagi matn ham kattalashadi. Tugmaning `font-size` ini o'zgartirsangiz, `em` dagi ichki bo'shliq ham u bilan birga o'sadi.

## CSS o'zgaruvchilari: palitra bir joyda

Bir xil rang saytda o'nlab joyda takrorlanadi. Uni almashtirish kerak bo'lsa, hammasini qidirib chiqish noqulay. **CSS o'zgaruvchilari** (custom properties) bu muammoni hal qiladi:

```html
<style>
  :root {
    --asosiy: #4f46e5;
    --ikkinchi: #f59e0b;
    --fon: #eef2ff;
  }
  body { background-color: var(--fon); font-family: Arial, sans-serif; }
  h2 { color: var(--asosiy); }
  .tugma { background-color: var(--asosiy); color: white; padding: 8px 14px; border: 0; }
  .belgi { border-left: 6px solid var(--ikkinchi); padding-left: 8px; }
</style>
<h2>Palitra</h2>
<p class="belgi">Ranglar bir joyda saqlangan.</p>
<button class="tugma">Tugma</button>
```

* `:root` — sahifaning eng yuqori elementi (`html`); u yerda e'lon qilingan o'zgaruvchi hamma joyda ishlaydi;
* `--asosiy: #4f46e5;` — o'zgaruvchi nomi ikki defis bilan boshlanadi;
* `var(--asosiy)` — o'zgaruvchining qiymatini olish.

`--asosiy` qiymatini `crimson` ga o'zgartiring — sarlavha ham, tugma ham birdaniga o'zgaradi.

## Nima qilish kerak

1. [coolors.co](https://coolors.co) saytida saytingiz uchun 3 rangdan iborat palitra tanlang (asosiy, qo'shimcha, fon).
2. `style.css` boshida `:root` ichida ularni o'zgaruvchi qilib yozing.
3. `body` foni, sarlavhalar va havolalar rangini `var(...)` orqali bering.
4. Sahifa shapkasiga `linear-gradient` fon bering.
5. Shrift o'lchamlarini `px` dan `rem` ga o'tkazing (16px = 1rem).
6. DevTools'da matn rangining kontrastini tekshiring: 4.5 dan kam bo'lsa, rangni to'qroq qiling.

## O'zingizni tekshiring

```quiz
? Qaysi biri qora rang **emas**?
- `#000`
- `rgb(0 0 0)`
- `black`
+ `#fff`
> `#fff` — oq rang (qisqa shaklda `#ffffff`).

? `rgb(0 0 255 / 50%)` qanday rang?
- To'liq ko'k
+ Yarim shaffof ko'k
- Yarim shaffof qizil
- Kulrang
> Uchta son — qizil, yashil, ko'k; `/ 50%` — shaffoflik.

? Gradientni qaysi xususiyatga yozish kerak?
- `color`
- `background-color`
+ `background-image` (yoki qisqa `background`)
- `gradient`
> Gradient — bu rasm, rang emas.

? `html` shrifti 16px bo'lsa, `2rem` necha piksel?
- 2px
- 16px
+ 32px
- 200px

? Fon rasmi blokni to'liq qoplashi uchun nima yoziladi?
+ `background-size: cover;`
- `background-repeat: cover;`
- `background-size: auto;`
- `background-position: full;`

? CSS o'zgaruvchisining qiymati qanday olinadi?
- `$asosiy`
- `--asosiy()`
+ `var(--asosiy)`
- `get(asosiy)`
```

## Topshiriqlar

### 1. Ikki usulda · Oson

Paragrafning fonini HEX ko'rinishida (`#dbeafe`), matn rangini esa `rgb()` ko'rinishida (to'q ko'k: `rgb(30 58 138)`) bering.

```html
<p>Bugun havo ochiq va iliq.</p>
```

```solution html
<style>
  p {
    background-color: #dbeafe;
    color: rgb(30 58 138);
    padding: 10px;
  }
</style>
<p>Bugun havo ochiq va iliq.</p>
```

### 2. Gradientli banner · Oson

`banner` klassli blokka chapdan o'ngga ikki rangli gradient fon bering, matni oq, katta va markazda bo'lsin.

```html
<div class="banner">Yangi o'quv yili muborak!</div>
```

```solution html
<style>
  .banner {
    background: linear-gradient(to right, #f97316, #ec4899);
    color: white;
    font-size: 28px;
    text-align: center;
    padding: 24px;
  }
</style>
<div class="banner">Yangi o'quv yili muborak!</div>
```

### 3. Rasmli sarlavha · O'rtacha

`manzara.svg` rasmi fonida (blokni to'liq qoplaydi, markazda) sarlavha yasang. Matn o'qilishi uchun u yarim shaffof qora fonli ichki blokda (`rgb(0 0 0 / 50%)`) tursin. Faqat ichki blok foni shaffof bo'lsin, matn esa aniq qolsin.

```solution html
<style>
  .qahramon {
    background-image: url("/static/img/frontend/manzara.svg");
    background-size: cover;
    background-position: center;
    padding: 40px 20px;
  }
  .qahramon h1 {
    background-color: rgb(0 0 0 / 50%);
    color: white;
    padding: 12px;
    font-family: Arial, sans-serif;
  }
</style>
<div class="qahramon">
  <h1>Tabiat qo'ynida dam oling</h1>
</div>
```

### 4. Nisbiy birliklar · O'rtacha

Kartochka yasang: kengligi otasining 60% i, sarlavhasi `2rem`, matni `1rem`, ichki bo'shlig'i (`padding`) `1.5rem`, tugmasining shrifti `1.25rem` va tugma ichki bo'shlig'i `em` da. Keyin `html` shriftini 20px qilib, hamma narsa mutanosib kattalashishini tekshiring.

```solution html
<style>
  html { font-size: 16px; }
  .karta {
    width: 60%;
    padding: 1.5rem;
    background-color: #f0fdf4;
    border: 2px solid #22c55e;
    font-family: Arial, sans-serif;
  }
  .karta h2 { font-size: 2rem; color: #15803d; }
  .karta p { font-size: 1rem; }
  .karta button {
    font-size: 1.25rem;
    padding: 0.4em 1em;
    background-color: #22c55e;
    color: white;
    border: 0;
  }
</style>
<div class="karta">
  <h2>Ekologiya to'garagi</h2>
  <p>Har shanba daraxt ekamiz va maktab bog'ini parvarish qilamiz.</p>
  <button>Qo'shilish</button>
</div>
```

### 5. Kunduzgi va tungi mavzu · Qiyin

Ob-havo kartochkasini CSS o'zgaruvchilari bilan yasang:

* `:root` da kamida to'rtta o'zgaruvchi: fon, matn, asosiy rang, chegara rangi;
* kartochkaning barcha ranglari faqat `var(...)` orqali berilgan;
* `tun` klassi o'zgaruvchilarga boshqa (tungi) qiymatlar beradi — kartochkaning o'z qoidalari o'zgarmaydi;
* sahifada ikkita kartochka: oddiy va `class="karta tun"`;
* sarlavha foni asosiy rangdan gradient bo'lsin.

```solution html
<style>
  :root {
    --fon: #f0f9ff;
    --matn: #0c4a6e;
    --asosiy: #0ea5e9;
    --chegara: #bae6fd;
  }
  .tun {
    --fon: #0f172a;
    --matn: #e2e8f0;
    --asosiy: #6366f1;
    --chegara: #334155;
  }
  .karta {
    background-color: var(--fon);
    color: var(--matn);
    border: 2px solid var(--chegara);
    width: 260px;
    margin-bottom: 12px;
    font-family: Arial, sans-serif;
  }
  .karta h2 {
    background: linear-gradient(to right, var(--asosiy), transparent);
    color: white;
    margin: 0;
    padding: 10px;
  }
  .karta p { padding: 0 10px; }
</style>
<div class="karta">
  <h2>☀️ Kunduz</h2>
  <p>Toshkent: +24°C, quyoshli.</p>
</div>
<div class="karta tun">
  <h2>🌙 Tun</h2>
  <p>Toshkent: +12°C, ochiq osmon.</p>
</div>
```
