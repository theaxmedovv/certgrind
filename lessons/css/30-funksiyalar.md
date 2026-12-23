---
title: CSS funksiyalari — calc, min, max, clamp va boshqalar
part: qiymatlar
summary: CSS funksiyasi nima; matematik funksiyalar — calc() (har xil birliklarni aralashtirish, operatorlar atrofida probel), min(), max(), clamp(); rang funksiyalari (rgb, hsl), url(), attr(), var(); funksiyalarni birga ishlatish
minutes: 25
w3s: css_math_functions css_functions
---

CSS funksiyasi — qiymat o'rniga yoziladigan, qavs ichida argumentlar oladigan ifoda. Ularning ko'pi bilan siz allaqachon tanishsiz: `rgb()`, `url()`, `attr()`, `counter()`. Bu darsda **matematik** funksiyalar o'rganiladi: ular yordamida o'lchamni hisoblash, «kamida shuncha, ko'pi bilan shuncha» degan shartlarni yozish mumkin.

## Qoidalar

1. `calc()` — hisob: `width: calc(100% - 40px);`. Har xil birliklarni aralashtirish mumkin: `%` va `px`, `rem` va `vw`.
2. `calc()` ichida `+` va `-` atrofida **probel majburiy**: `calc(100% - 40px)` to'g'ri, `calc(100%-40px)` ishlamaydi. `*` va `/` da probel ixtiyoriy, lekin bittasi son bo'lishi kerak.
3. `min(a, b, ...)` — eng **kichik** qiymatni oladi: `width: min(100%, 600px);` — ko'pi bilan 600px.
4. `max(a, b, ...)` — eng **katta** qiymatni oladi: `font-size: max(16px, 1.2vw);` — kamida 16px.
5. `clamp(eng_kichik, istalgan, eng_katta)` — qiymat oraliqda ushlab turiladi: `clamp(1rem, 4vw, 2.5rem)`.
6. Funksiyalarni ichma-ich yozish mumkin: `calc(min(100%, 800px) - 2rem)`.
7. Boshqa ko'p ishlatiladigan funksiyalar: `rgb()`/`hsl()` (rang), `url()` (fayl), `var()` (o'zgaruvchi — 47-dars), `attr()` (atribut qiymati), `linear-gradient()` (35-dars), `translate()` (37-dars).

## calc()

```html
<style>
  .konteyner { width: 100%; background: #f1f5f9; padding: 6px 0; }
  .yon { float: left; width: 120px; background: #c7d2fe; padding: 8px; box-sizing: border-box; }
  .asosiy { margin-left: 120px; width: calc(100% - 120px); background: #fde68a; padding: 8px; box-sizing: border-box; }
  .ikki { display: flow-root; }
  .k { float: left; width: calc((100% - 20px) / 3); margin-right: 10px; height: 50px; background: #a7f3d0; }
  .k:last-child { margin-right: 0; }
</style>
<div class="konteyner ikki">
  <div class="yon">120px</div>
  <div class="asosiy">calc(100% - 120px) — qolgan hamma joy</div>
</div>
<div class="ikki" style="margin-top: 8px;">
  <div class="k"></div><div class="k"></div><div class="k"></div>
</div>
```

* asosiy qism kengligi: butun kenglik minus yon panel. Foiz va piksel aralashdi — buni oddiy son bilan yozib bo'lmaydi;
* pastdagi uchta blok: `(100% - 20px) / 3` — ikki oraliq (2 × 10px) ayirilib, qolgani teng uchga bo'lindi.

## min() va max()

Natija oynasini kengaytirib-toraytirib ko'ring:

```html
<style>
  .minb { width: min(100%, 400px); background: #bbf7d0; padding: 8px; box-sizing: border-box; margin-bottom: 8px; }
  .maxb { width: max(50%, 220px); background: #fecaca; padding: 8px; box-sizing: border-box; margin-bottom: 8px; }
  .shrift { font-size: max(16px, 3vw); }
</style>
<div class="minb">min(100%, 400px) — keng oynada 400px, tor oynada 100%</div>
<div class="maxb">max(50%, 220px) — odatda yarim kenglik, lekin hech qachon 220px dan tor emas</div>
<p class="shrift">max(16px, 3vw) — oyna bilan kattalashadi, lekin 16px dan kichik bo'lmaydi</p>
```

* `min(100%, 400px)` — `max-width: 400px` bilan bir xil natija, faqat bitta qatorda;
* `max(50%, 220px)` — tor oynada 50% juda kichik bo'lib qolsa, 220px tanlanadi;
* `min()` «chegaradan oshmasin», `max()` «chegaradan kamaymasin» degani — nomi teskari tuyulishi mumkin, eslab qoling.

## clamp()

```html
<style>
  .sarlavha { font-size: clamp(1.2rem, 5vw, 2.6rem); margin: 4px 0; font-family: Arial; }
  .quti { width: clamp(180px, 60%, 480px); padding: clamp(8px, 2vw, 24px); background: #e0e7ff; box-sizing: border-box; }
</style>
<h2 class="sarlavha">Oynaga moslashadigan sarlavha</h2>
<div class="quti">clamp(180px, 60%, 480px) kenglik va oynaga qarab o'zgaradigan padding</div>
```

`clamp(MIN, ISTALGAN, MAX)` = `max(MIN, min(ISTALGAN, MAX))`:

| Oyna | 5vw | Natija |
|---|---|---|
| 300px | 15px | 19.2px (1.2rem — pastki chegara) |
| 600px | 30px | 30px |
| 1200px | 60px | 41.6px (2.6rem — yuqori chegara) |

Bu bilan sarlavha telefonda juda kichik, katta ekranda juda katta bo'lib ketmaydi — media query yozmasdan.

## Boshqa funksiyalar

```html
<style>
  .f { padding: 10px; margin: 6px 0; font-family: Arial; color: white; border-radius: 8px; }
  .r { background: rgb(37 99 235); }
  .h { background: hsl(150 60% 35%); }
  .g { background: linear-gradient(90deg, #f97316, #db2777); }
  .u { background: #1e293b url("/static/img/frontend/olma.svg") no-repeat right 10px center / 30px; }
  .a::after { content: " — " attr(data-izoh); opacity: 0.8; }
</style>
<div class="f r">rgb() — rang</div>
<div class="f h">hsl() — rang</div>
<div class="f g">linear-gradient() — gradient</div>
<div class="f u">url() — fon rasmi</div>
<div class="f r a" data-izoh="attr() bilan atributdan olingan matn">attr()</div>
```

Funksiya nomidan keyin qavs **darhol** yoziladi: `rgb (0, 0, 0)` — xato, `rgb(0, 0, 0)` — to'g'ri.

## Nima qilish kerak

1. «Hammasi, minus shuncha piksel» kerak bo'lganda `calc()` ishlating va `-` atrofiga probel qo'ying.
2. Konteynerlar uchun `width: min(100%, 1100px)` yozuvini sinab ko'ring.
3. Sarlavhalar o'lchamini `clamp()` bilan bering — telefon va kompyuterda alohida qoida yozish shart bo'lmaydi.
4. Funksiya ishlamasa: qavs oldidagi probel, `+`/`-` atrofidagi probel va birliklarni tekshiring.

## O'zingizni tekshiring

```quiz
? Qaysi yozuv to'g'ri ishlaydi?
- `calc(100%-20px)`
+ `calc(100% - 20px)`
- `calc 100% - 20px`
- `calc(100% minus 20px)`

? `width: min(100%, 500px);` keng oynada (1000px) qancha bo'ladi?
- 1000px
+ 500px
- 100px
- 50%

? `font-size: max(14px, 2vw);` 400px li oynada qancha bo'ladi?
- 8px
+ 14px
- 2vw = 8px, shuning uchun 8px
- 400px

? `clamp(1rem, 4vw, 2rem)` da birinchi qiymat nima?
+ Eng kichik ruxsat etilgan qiymat
- Eng katta qiymat
- Istalgan qiymat
- Qadam

? Har xil birliklarni (% va px) aralashtirib hisoblash uchun qaysi funksiya?
- `attr()`
- `url()`
+ `calc()`
- `rgb()`
```

## Topshiriqlar

### 1. Yon panel va kontent · Oson

200px li yon panel va qolgan joyni egallaydigan asosiy qism yasang (`calc(100% - 200px)`), ikkalasi yonma-yon (`display: flex` yoki float).

```solution html
<style>
  .maket { display: flex; }
  .yon { width: 200px; background: #e2e8f0; padding: 10px; box-sizing: border-box; }
  .asosiy { width: calc(100% - 200px); background: #f8fafc; padding: 10px; box-sizing: border-box; }
</style>
<div class="maket">
  <div class="yon">Yon panel</div>
  <div class="asosiy">Asosiy qism</div>
</div>
```

### 2. Cheklangan konteyner · Oson

`width: min(100%, 360px)` li, markazdagi karta yasang. Natija oynasini toraytirib, u qanday torayishini tekshiring.

```solution html
<style>
  .karta { width: min(100%, 360px); margin: 0 auto; padding: 16px; box-sizing: border-box; border: 1px solid #cbd5e1; border-radius: 8px; }
</style>
<div class="karta">Keng oynada 360px, tor oynada to'liq kenglik.</div>
```

### 3. To'rt teng ustun · O'rtacha

To'rtta yonma-yon blok yasang: orasida 12px masofa, kengligi `calc((100% - 36px) / 4)` (float bilan, oxirgisida o'ng margin yo'q). Ota-element float'larni o'rab olsin.

```solution html
<style>
  .qator { display: flow-root; }
  .b { float: left; width: calc((100% - 36px) / 4); margin-right: 12px; height: 60px; background: #c4b5fd; }
  .b:last-child { margin-right: 0; }
</style>
<div class="qator">
  <div class="b"></div><div class="b"></div><div class="b"></div><div class="b"></div>
</div>
```

### 4. Moslashuvchan sarlavhalar · O'rtacha

`h1` uchun `clamp(1.5rem, 5vw, 3rem)`, `h2` uchun `clamp(1.2rem, 3.5vw, 2rem)`, matn uchun `max(1rem, 1.2vw)` yozing va natija oynasini o'zgartirib tekshiring.

```solution html
<style>
  h1 { font-size: clamp(1.5rem, 5vw, 3rem); }
  h2 { font-size: clamp(1.2rem, 3.5vw, 2rem); }
  p { font-size: max(1rem, 1.2vw); }
</style>
<h1>Asosiy sarlavha</h1>
<h2>Kichik sarlavha</h2>
<p>Oddiy matn hech qachon 1rem dan kichik bo'lmaydi.</p>
```

### 5. Moslashuvchan bo'lim · Qiyin

Bo'lim yasang: kengligi `min(100% - 2rem, 900px)` (har ikki yonda kamida 1rem joy qoladi), markazda; ichki padding `clamp(12px, 4vw, 40px)`; sarlavha `clamp()` bilan; ichida ikkita karta — har biri `calc(50% - 8px)` kenglikda, orasida 16px, 500px dan tor oynada esa `@media` bilan to'liq kenglikda.

```solution html
<style>
  * { box-sizing: border-box; }
  .bolim { width: min(100% - 2rem, 900px); margin: 0 auto; padding: clamp(12px, 4vw, 40px); background: #f8fafc; border-radius: 12px; font-family: Arial; }
  .bolim h2 { margin-top: 0; font-size: clamp(1.3rem, 4vw, 2.2rem); }
  .kartalar { display: flex; flex-wrap: wrap; gap: 16px; }
  .karta { width: calc(50% - 8px); padding: 14px; background: white; border: 1px solid #e2e8f0; border-radius: 8px; }
  @media (max-width: 500px) { .karta { width: 100%; } }
</style>
<section class="bolim">
  <h2>Bizning kurslar</h2>
  <div class="kartalar">
    <div class="karta">HTML va CSS darslari</div>
    <div class="karta">Python — 22 ta dars</div>
  </div>
</section>
```
