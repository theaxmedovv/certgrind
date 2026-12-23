---
title: 3D transform — perspektiva, aylanuvchi karta, kub va karusel
part: advanced
summary: 3D o'qlar (X, Y, Z); rotateX, rotateY, rotateZ, translateZ; perspective xususiyati va perspective() funksiyasi; perspective-origin; transform-style: preserve-3d; backface-visibility; aylanuvchi karta (card flip), 3D kub va karusel
minutes: 30
w3s: css3_3dtransforms css3_3dtransforms_perspective css3_3dtransforms_cardflip css3_3dtransforms_cube css3_3dtransforms_carousel
---

2D transformlar tekislikda ishlaydi: chapga-o'ngga (X) va tepaga-pastga (Y). 3D transformlarga uchinchi o'q qo'shiladi — **Z**, ekrandan sizga qarab yo'nalgan o'q. Bu bilan elementni eshik kabi ochish, tanga kabi aylantirish, kub yoki karusel yasash mumkin. Lekin chuqurlik sezilishi uchun **perspektiva** kerak — busiz 3D aylanish shunchaki torayish yoki qisqarish bo'lib ko'rinadi.

## Qoidalar

1. `rotateX(a)` — gorizontal o'q atrofida aylanish (oldinga yoki orqaga egilish), `rotateY(a)` — vertikal o'q atrofida (eshik kabi), `rotateZ(a)` — oddiy `rotate()` bilan bir xil.
2. `translateZ(100px)` — elementni ko'ruvchi tomonga yaqinlashtiradi (manfiy qiymat — uzoqlashtiradi). Perspektivasiz ko'rinmaydi.
3. `perspective: 600px;` **ota-elementga** beriladi — ko'ruvchi qancha uzoqda turibdi. Kichik qiymat (300px) — kuchli, qo'pol effekt; katta (1200px) — yumshoq.
4. `transform: perspective(600px) rotateY(40deg);` — perspektivani bitta elementning o'ziga berish. U ro'yxatda **birinchi** turishi kerak.
5. `perspective-origin` — ko'ruvchi qaysi nuqtadan qarayapti (standart — markaz).
6. `transform-style: preserve-3d;` — ichki elementlar ham 3D fazoda qoladi. Kub va karusel uchun shart: busiz bolalar ota-elementning tekisligiga «yopishib» qoladi.
7. `backface-visibility: hidden;` — element orqa tomoni bilan burilganda ko'rinmaydi. Aylanuvchi kartaning ikki tomoni uchun shart.

## rotateX, rotateY va perspektiva

```html
<style>
  .sahna { display: inline-block; perspective: 500px; margin: 10px 16px; vertical-align: top; text-align: center; font: 11px Arial; }
  .p { width: 90px; height: 90px; background: #60a5fa; color: white; font: bold 13px/90px Arial; margin-bottom: 6px; }
</style>
<div class="sahna"><div class="p">0</div>asl</div>
<div class="sahna"><div class="p" style="transform: rotateX(50deg);">X 50</div>rotateX</div>
<div class="sahna"><div class="p" style="transform: rotateY(50deg);">Y 50</div>rotateY</div>
<div class="sahna"><div class="p" style="transform: rotateZ(30deg);">Z 30</div>rotateZ</div>
<div class="sahna"><div class="p" style="transform: translateZ(80px);">Z+80</div>translateZ</div>
```

* `rotateX` — tepa qismi uzoqlashib, «stol ustida yotgan» kabi ko'rinadi;
* `rotateY` — eshik kabi: bir cheti yaqin, ikkinchisi uzoq;
* `translateZ(80px)` — element bizga yaqinlashdi, shuning uchun kattaroq ko'rinadi;
* `.sahna` ga berilgan `perspective: 500px` bo'lmasa, oxirgi blok o'zgarmasdi, qolganlari esa shunchaki torayardi.

### Perspektiva kuchi

```html
<style>
  .ps { display: inline-block; margin: 10px 20px; text-align: center; font: 11px Arial; }
  .ps div { width: 100px; height: 70px; background: #f472b6; transform: rotateY(55deg); margin-bottom: 8px; }
</style>
<div class="ps" style="perspective: 200px;"><div></div>200px — kuchli</div>
<div class="ps" style="perspective: 600px;"><div></div>600px</div>
<div class="ps" style="perspective: 2000px;"><div></div>2000px — yumshoq</div>
<div class="ps" style="perspective: 400px; perspective-origin: left top;"><div></div>origin: left top</div>
```

Burchak hamma joyda bir xil — 55 daraja. Farq faqat ko'ruvchining uzoqligi va joyida.

## Aylanuvchi karta

Kartaning ustiga keling:

```html
<style>
  .karta { width: 180px; height: 120px; perspective: 800px; font-family: Arial; }
  .ichki { position: relative; width: 100%; height: 100%; transition: transform 0.6s; transform-style: preserve-3d; }
  .karta:hover .ichki { transform: rotateY(180deg); }
  .old, .orqa { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center;
                border-radius: 12px; backface-visibility: hidden; color: white; font-size: 18px; }
  .old { background: #2563eb; }
  .orqa { background: #16a34a; transform: rotateY(180deg); }
</style>
<div class="karta">
  <div class="ichki">
    <div class="old">Savol: 2 + 2?</div>
    <div class="orqa">Javob: 4</div>
  </div>
</div>
```

Qanday ishlaydi:

1. `.karta` — perspektiva beruvchi «sahna»;
2. `.ichki` — aylanadigan qism, `preserve-3d` bilan ikki tomonini 3D fazoda saqlaydi;
3. `.old` va `.orqa` ustma-ust turadi (`position: absolute; inset: 0`), orqa tomon oldindan 180 daraja burilgan;
4. `backface-visibility: hidden` — teskari turgan tomon ko'rinmaydi, shuning uchun avval faqat old tomon ko'rinadi;
5. hover'da `.ichki` 180 daraja buriladi: old teskari bo'lib yashirinadi, orqa to'g'ri bo'lib ko'rinadi.

## 3D kub va karusel

```html
<style>
  .k-sahna { width: 100px; height: 100px; margin: 40px; perspective: 500px; display: inline-block; vertical-align: middle; }
  .kub { position: relative; width: 100%; height: 100%; transform-style: preserve-3d; transform: rotateX(-25deg) rotateY(-35deg); transition: transform 1s; }
  .k-sahna:hover .kub { transform: rotateX(-25deg) rotateY(145deg); }
  .yuz { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; font: bold 20px Arial; color: white; opacity: 0.9; }
  .y1 { background: #ef4444; transform: translateZ(50px); }
  .y2 { background: #f97316; transform: rotateY(180deg) translateZ(50px); }
  .y3 { background: #22c55e; transform: rotateY(90deg) translateZ(50px); }
  .y4 { background: #3b82f6; transform: rotateY(-90deg) translateZ(50px); }
  .y5 { background: #a855f7; transform: rotateX(90deg) translateZ(50px); }
  .y6 { background: #eab308; transform: rotateX(-90deg) translateZ(50px); }

  .kr-sahna { width: 90px; height: 60px; margin: 30px 90px; perspective: 600px; display: inline-block; vertical-align: middle; }
  .karusel { position: relative; width: 100%; height: 100%; transform-style: preserve-3d; transform: translateZ(-100px) rotateY(0deg); transition: transform 1s; }
  .kr-sahna:hover .karusel { transform: translateZ(-100px) rotateY(-120deg); }
  .kr { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; border-radius: 8px; color: white; font: bold 16px Arial; }
  .kr:nth-child(1) { background: #0ea5e9; transform: rotateY(0deg) translateZ(100px); }
  .kr:nth-child(2) { background: #14b8a6; transform: rotateY(60deg) translateZ(100px); }
  .kr:nth-child(3) { background: #8b5cf6; transform: rotateY(120deg) translateZ(100px); }
  .kr:nth-child(4) { background: #ec4899; transform: rotateY(180deg) translateZ(100px); }
  .kr:nth-child(5) { background: #f97316; transform: rotateY(240deg) translateZ(100px); }
  .kr:nth-child(6) { background: #84cc16; transform: rotateY(300deg) translateZ(100px); }
</style>
<div class="k-sahna">
  <div class="kub">
    <div class="yuz y1">1</div><div class="yuz y2">2</div><div class="yuz y3">3</div>
    <div class="yuz y4">4</div><div class="yuz y5">5</div><div class="yuz y6">6</div>
  </div>
</div>
<div class="kr-sahna">
  <div class="karusel">
    <div class="kr">1</div><div class="kr">2</div><div class="kr">3</div>
    <div class="kr">4</div><div class="kr">5</div><div class="kr">6</div>
  </div>
</div>
```

**Kub:** oltita yuz ustma-ust turadi, har biri avval kerakli yo'nalishga buriladi (`rotateY(90deg)` — o'ng tomon, `rotateX(90deg)` — tepa), keyin markazdan 50px (tomonning yarmi) uzoqlashtiriladi (`translateZ(50px)`). Ota-element `.kub` ni aylantirsak, hamma yuzlar birga aylanadi. Ustiga keling — kub 180 daraja buriladi.

**Karusel:** oltita karta doira bo'ylab joylashgan: har biri 60 daraja (360 ÷ 6) farq bilan burilib, markazdan 100px uzoqlashtirilgan. `.karusel` butunlay `translateZ(-100px)` bilan orqaga surilgan, shunda old karta odatdagi o'lchamda ko'rinadi. Hover'da karusel 120 daraja aylanadi — ikki karta oldinga o'tadi.

## Nima qilish kerak

1. 3D effekt ishlamasa, avval ota-elementda `perspective` borligini tekshiring.
2. Ichki elementlar 3D fazoda qolishi kerak bo'lsa — `transform-style: preserve-3d`.
3. Ikki tomonli kartada ikkala tomonga `backface-visibility: hidden`, orqa tomonga `rotateY(180deg)` bering.
4. Kub yasashda: avval yuzni buring, keyin `translateZ` bilan tomonning yarmicha suring — tartib muhim.
5. 3D effektlarni bezak uchun kamroq ishlating va `prefers-reduced-motion` ni hisobga oling.

## O'zingizni tekshiring

```quiz
? Eshik ochilgandek (vertikal o'q atrofida) aylantirish uchun?
- `rotateX()`
+ `rotateY()`
- `rotateZ()`
- `skewY()`

? `perspective: 800px;` odatda qaysi elementga beriladi?
- Aylanadigan elementning bolalariga
+ Ota-elementga (sahnaga)
- Faqat `body` ga
- `html` ga

? Kichik `perspective` qiymati (masalan, 200px) qanday effekt beradi?
+ Kuchli, keskin 3D effekt
- Yumshoq, deyarli sezilmaydigan effekt
- Effekt yo'q
- Element yo'qoladi

? Aylanuvchi kartada orqa tomon oldindan ko'rinib turmasligi uchun?
- `opacity: 0;`
+ `backface-visibility: hidden;`
- `display: none;`
- `z-index: -1;`

? Kub yuzlari ota-element bilan birga 3D fazoda aylanishi uchun ota-elementga nima beriladi?
- `perspective-origin: center;`
- `position: relative;`
+ `transform-style: preserve-3d;`
- `overflow: hidden;`
```

## Topshiriqlar

### 1. Egilgan karta · Oson

Perspektivasi 600px bo'lgan sahna ichida 160×100px karta yasang va uni `rotateX(35deg)` bilan egib qo'ying.

```solution html
<style>
  .sahna { perspective: 600px; padding: 20px; }
  .karta { width: 160px; height: 100px; background: #0ea5e9; color: white; display: flex; align-items: center; justify-content: center; transform: rotateX(35deg); }
</style>
<div class="sahna"><div class="karta">Egilgan</div></div>
```

### 2. Ochilayotgan eshik · Oson

Eshik (80×140px, jigarrang) hover'da chap cheti atrofida 70 daraja ochilsin: `transform-origin: left`, `rotateY(-70deg)`, `transition` bilan. Sahnaga `perspective: 500px`.

```solution html
<style>
  .sahna { perspective: 500px; width: 80px; padding: 10px 40px; }
  .eshik { width: 80px; height: 140px; background: #92400e; transform-origin: left; transition: transform 0.6s; }
  .sahna:hover .eshik { transform: rotateY(-70deg); }
</style>
<div class="sahna"><div class="eshik"></div></div>
```

### 3. Lug'at kartasi · O'rtacha

Ikki tomonli aylanuvchi karta yasang: old tomonida inglizcha so'z («apple»), orqa tomonida tarjimasi («olma»). Hover'da Y o'qi bo'yicha 180 daraja aylansin. `preserve-3d` va `backface-visibility` ishlating.

```solution html
<style>
  .karta { width: 160px; height: 100px; perspective: 700px; font-family: Arial; }
  .ichki { position: relative; width: 100%; height: 100%; transform-style: preserve-3d; transition: transform 0.6s; }
  .karta:hover .ichki { transform: rotateY(180deg); }
  .t { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; border-radius: 10px; backface-visibility: hidden; font-size: 22px; }
  .old { background: #fef3c7; }
  .orqa { background: #dcfce7; transform: rotateY(180deg); }
</style>
<div class="karta">
  <div class="ichki">
    <div class="t old">apple</div>
    <div class="t orqa">olma</div>
  </div>
</div>
```

### 4. Vertikal aylanadigan karta · O'rtacha

Karta X o'qi bo'yicha aylansin: old tomonida «Narxi?», orqasida «50 000 so'm». Orqa tomon `rotateX(180deg)` bilan, hover'da ichki qism `rotateX(180deg)`.

```solution html
<style>
  .karta { width: 180px; height: 60px; perspective: 600px; font-family: Arial; }
  .ichki { position: relative; width: 100%; height: 100%; transform-style: preserve-3d; transition: transform 0.5s; }
  .karta:hover .ichki { transform: rotateX(180deg); }
  .t { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; border-radius: 8px; color: white; backface-visibility: hidden; }
  .old { background: #4f46e5; }
  .orqa { background: #059669; transform: rotateX(180deg); }
</style>
<div class="karta">
  <div class="ichki">
    <div class="t old">Narxi?</div>
    <div class="t orqa">50 000 so'm</div>
  </div>
</div>
```

### 5. Zar (kub) · Qiyin

120px li kub-zar yasang: oltita yuz, har birida nuqtalar o'rniga raqam (1–6), yuzlari oq, 2px qora chegara. Kub `rotateX(-30deg) rotateY(-40deg)` holatida tursin, hover'da `rotateX(-30deg) rotateY(320deg)` ga 1.5 soniyada aylansin. Yuzlar: oldi `translateZ(60px)`, orqa `rotateY(180deg) translateZ(60px)`, o'ng `rotateY(90deg)`, chap `rotateY(-90deg)`, tepa `rotateX(90deg)`, past `rotateX(-90deg)` — hammasi `translateZ(60px)` bilan.

```solution html
<style>
  .sahna { width: 120px; height: 120px; margin: 50px; perspective: 600px; }
  .zar { position: relative; width: 100%; height: 100%; transform-style: preserve-3d; transform: rotateX(-30deg) rotateY(-40deg); transition: transform 1.5s; }
  .sahna:hover .zar { transform: rotateX(-30deg) rotateY(320deg); }
  .yuz { position: absolute; inset: 0; box-sizing: border-box; background: white; border: 2px solid #0f172a; border-radius: 12px; display: flex; align-items: center; justify-content: center; font: bold 36px Arial; }
  .oldi { transform: translateZ(60px); }
  .orqa { transform: rotateY(180deg) translateZ(60px); }
  .ong { transform: rotateY(90deg) translateZ(60px); }
  .chap { transform: rotateY(-90deg) translateZ(60px); }
  .tepa { transform: rotateX(90deg) translateZ(60px); }
  .past { transform: rotateX(-90deg) translateZ(60px); }
</style>
<div class="sahna">
  <div class="zar">
    <div class="yuz oldi">1</div>
    <div class="yuz orqa">6</div>
    <div class="yuz ong">3</div>
    <div class="yuz chap">4</div>
    <div class="yuz tepa">2</div>
    <div class="yuz past">5</div>
  </div>
</div>
```
