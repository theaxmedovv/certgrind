---
title: 2D transform — siljitish, aylantirish, masshtab va qiyshaytirish
part: advanced
summary: transform xususiyati; translate(), translateX/Y; rotate() va deg birligi; scale(), scaleX/Y, manfiy masshtab (ko'zgu); skew(), skewX/Y; matrix(); bir nechta transform va ularning tartibi; transform-origin; transform maketni surmasligi
minutes: 25
w3s: css3_2dtransforms css3_2dtransforms_scale css3_2dtransforms_skew
---

`transform` elementni chizilgandan keyin o'zgartiradi: suradi, aylantiradi, kattalashtiradi yoki qiyshaytiradi. Uning muhim xususiyati — maket **o'zgarmaydi**: element o'z joyini egallab turaveradi, qo'shnilar surilmaydi, faqat element ko'rinishi o'zgaradi. Shuning uchun transform animatsiya va hover effektlari uchun eng qulay va tez vosita.

## Qoidalar

1. `transform: translate(x, y);` — elementni suradi: `translate(30px, 10px)`, `translateX(50%)`, `translateY(-8px)`. Foiz elementning **o'z** o'lchamiga nisbatan.
2. `transform: rotate(45deg);` — soat mili bo'yicha aylantiradi; manfiy burchak — teskari. `turn` birligi ham bor: `0.5turn` = 180deg.
3. `transform: scale(1.5);` — kattalashtiradi, `scale(0.5)` — kichraytiradi, `scale(2, 1)` yoki `scaleX(2)` — faqat eniga. `scaleX(-1)` — ko'zgudagi aksi.
4. `transform: skew(20deg, 10deg);` — qiyshaytiradi; `skewX()`, `skewY()` — bitta o'q bo'yicha.
5. Bir nechta funksiya bitta `transform` ichida probel bilan yoziladi: `transform: translateX(40px) rotate(20deg);`. Ikkinchi `transform` qoidasi birinchisini **almashtiradi**, qo'shmaydi.
6. Funksiyalar tartibi muhim: `rotate` keyin `translate` va `translate` keyin `rotate` har xil natija beradi.
7. `transform-origin` — aylantirish va masshtab markazi: `center` (standart), `top left`, `0 100%` va hokazo.

## translate va rotate

```html
<style>
  .sahna { position: relative; height: 90px; border: 1px dashed #94a3b8; margin-bottom: 10px; }
  .q { position: absolute; top: 20px; left: 20px; width: 60px; height: 50px; background: #93c5fd; font: 11px Arial; padding: 3px; box-sizing: border-box; }
  .asl { background: none; border: 2px dashed #1d4ed8; }
  .tr { transform: translate(90px, 15px); background: #fde68a; }
  .ro { left: 200px; transform: rotate(30deg); background: #fca5a5; }
  .ro2 { left: 290px; transform: rotate(-0.125turn); background: #c4b5fd; }
</style>
<div class="sahna">
  <div class="q asl">asl joy</div>
  <div class="q tr">translate</div>
  <div class="q ro">30deg</div>
  <div class="q ro2">-0.125turn</div>
</div>
```

* sariq blok asl joyidan (shtrixli ramka) 90px o'ngga va 15px pastga surildi;
* qizil — soat mili bo'yicha 30 daraja, binafsha — teskari 45 daraja (0.125 × 360);
* hech qaysi blok qo'shnisini surmadi.

`translate(-50%, -50%)` — elementni o'z o'lchamining yarmicha orqaga suradi. 15- va 18-darslardagi markazlash usuli aynan shunga asoslangan.

## scale

```html
<style>
  .sc { display: inline-block; width: 70px; height: 70px; margin: 22px; background: #86efac; text-align: center; font: 12px/70px Arial; vertical-align: middle; }
  .kartochka { display: inline-block; width: 110px; padding: 12px; margin: 10px; background: white; border: 1px solid #e2e8f0; border-radius: 10px; transition: transform 0.2s; font-family: Arial; }
  .kartochka:hover { transform: scale(1.08); }
</style>
<div class="sc">1</div>
<div class="sc" style="transform: scale(1.4);">1.4</div>
<div class="sc" style="transform: scale(0.6);">0.6</div>
<div class="sc" style="transform: scaleX(1.6);">X 1.6</div>
<div class="sc" style="transform: scaleX(-1);">ko'zgu</div>
<br>
<div class="kartochka">Ustiga keling</div><div class="kartochka">Men ham</div>
```

* `scale(1.4)` — 40% kattaroq, lekin qo'shnilar surilmadi (blok ular ustiga chiqishi mumkin);
* `scaleX(-1)` — gorizontal ko'zgu: matn teskari o'qiladi;
* kartochkalar hover'da biroz kattalashadi — eng ko'p ishlatiladigan effektlardan biri.

## skew va matrix

```html
<style>
  .sk { display: inline-block; width: 90px; height: 60px; margin: 14px; background: #fdba74; font: 11px/60px Arial; text-align: center; }
  .lenta { display: inline-block; padding: 8px 26px; background: #dc2626; color: white; font: bold 14px Arial; transform: skewX(-15deg); }
  .lenta span { display: inline-block; transform: skewX(15deg); }
</style>
<div class="sk" style="transform: skewX(20deg);">skewX(20deg)</div>
<div class="sk" style="transform: skewY(15deg);">skewY(15deg)</div>
<div class="sk" style="transform: skew(15deg, 10deg);">skew(15, 10)</div>
<div class="sk" style="transform: matrix(1, 0.2, 0.3, 1, 10, 0);">matrix</div>
<br>
<div class="lenta"><span>CHEGIRMA</span></div>
```

* `skewX` — gorizontal qiyshaytirish (to'rtburchak parallelogrammga aylanadi);
* «CHEGIRMA» lentasi: blok `-15deg` qiyshaytirildi, ichidagi matn esa `+15deg` bilan to'g'rilandi — fon qiya, matn tik;
* `matrix(a, b, c, d, e, f)` — hamma 2D transformlarni bitta funksiyada yozadi (masshtab, qiyshaytirish, siljitish). Qo'lda kam yoziladi, lekin brauzer ichida transformlar aynan shunday saqlanadi.

## Bir nechta transform, tartib va markaz

```html
<style>
  .t { position: relative; height: 130px; border: 1px dashed #94a3b8; margin-bottom: 10px; }
  .t div { position: absolute; top: 40px; left: 30px; width: 50px; height: 40px; font: 10px Arial; padding: 2px; box-sizing: border-box; }
  .a { background: #a5b4fc; transform: translateX(120px) rotate(45deg); }
  .b { background: #f9a8d4; transform: rotate(45deg) translateX(120px); }
  .o { display: inline-block; width: 80px; height: 50px; margin: 20px 30px; background: #67e8f9; font: 10px Arial; transform: rotate(20deg); }
</style>
<div class="t"><div class="a">avval translate</div><div class="b">avval rotate</div></div>
<div class="o" style="transform-origin: center;">center</div>
<div class="o" style="transform-origin: top left;">top left</div>
<div class="o" style="transform-origin: bottom right;">bottom right</div>
```

* ko'k: avval o'ngga surildi, keyin joyida aylandi; pushti: avval aylandi, keyin **aylangan yo'nalish** bo'yicha surildi — boshqa joyga tushdi;
* `transform-origin` — 20 daraja aylanish har xil nuqta atrofida bo'ldi: markaz, chap yuqori yoki o'ng pastki burchak.

## Nima qilish kerak

1. Hover effektlarida joyni o'zgartirish uchun `margin`/`top` emas, `transform` ishlating — maket surilmaydi va animatsiya silliqroq.
2. Bir nechta transformni bitta qatorda yozing; ikkinchi `transform` qoidasi birinchisini o'chirishini eslang.
3. Ikonkani teskari qilish uchun (masalan, «orqaga» strelka) `scaleX(-1)` ishlating.
4. Aylantirish markazini kerak bo'lganda `transform-origin` bilan o'zgartiring (eshik, soat mili kabi).
5. **F12** → Styles da transform qiymatlarini o'zgartirib, natijani darhol ko'ring.

## O'zingizni tekshiring

```quiz
? `transform: translateX(50%);` da foiz nimaga nisbatan?
- Ota-elementning kengligiga
+ Elementning o'z kengligiga
- Oyna kengligiga
- Shrift o'lchamiga

? Element transform bilan kattalashganda qo'shni elementlar nima bo'ladi?
- Surilib joy beradi
+ Joyida qoladi — transform maketni o'zgartirmaydi
- Kichrayadi
- Yo'qoladi

? `.a { transform: rotate(10deg); } .a:hover { transform: scale(1.2); }` — hover'da element aylangan holda qoladimi?
- Ha, ikkalasi qo'shiladi
+ Yo'q, ikkinchi transform birinchisini almashtiradi
- Faqat masshtab bekor bo'ladi
- Element yo'qoladi

? Gorizontal ko'zgu aksi uchun?
- `rotate(180deg)`
+ `scaleX(-1)`
- `skewX(180deg)`
- `translateX(-100%)`

? Element chap yuqori burchagi atrofida aylanishi uchun?
- `transform: rotate(30deg) top left;`
+ `transform-origin: top left;`
- `rotate-origin: top left;`
- `position: top left;`

? `0.25turn` necha daraja?
- 25deg
+ 90deg
- 45deg
- 180deg
```

## Topshiriqlar

### 1. To'rt transform · Oson

To'rtta bir xil kvadrat yozing va har biriga bitta transform bering: `translateY(20px)`, `rotate(45deg)`, `scale(0.7)`, `skewX(20deg)`.

```solution html
<style>
  .q { display: inline-block; width: 60px; height: 60px; margin: 20px; background: #60a5fa; }
</style>
<div class="q" style="transform: translateY(20px);"></div>
<div class="q" style="transform: rotate(45deg);"></div>
<div class="q" style="transform: scale(0.7);"></div>
<div class="q" style="transform: skewX(20deg);"></div>
```

### 2. Romb · Oson

80×80px kvadratni 45 daraja aylantirib romb yasang, ichidagi matn tik tursin (ichki `span` ga `rotate(-45deg)`).

```solution html
<style>
  .romb { width: 80px; height: 80px; margin: 30px; background: #f472b6; transform: rotate(45deg); display: flex; align-items: center; justify-content: center; }
  .romb span { transform: rotate(-45deg); color: white; font-weight: bold; }
</style>
<div class="romb"><span>A</span></div>
```

### 3. Hover kartalar · O'rtacha

Uchta karta yasang: hover'da birinchisi 6px tepaga ko'tarilsin, ikkinchisi 1.05 marta kattalashsin, uchinchisi 3 daraja aylansin. Hammasida `transition: transform 0.2s`.

```solution html
<style>
  .k { display: inline-block; width: 110px; padding: 16px; margin: 10px; background: white; border: 1px solid #e2e8f0; border-radius: 10px; transition: transform 0.2s; }
  .kotar:hover { transform: translateY(-6px); }
  .katta:hover { transform: scale(1.05); }
  .ayla:hover { transform: rotate(3deg); }
</style>
<div class="k kotar">Ko'tariladi</div>
<div class="k katta">Kattalashadi</div>
<div class="k ayla">Aylanadi</div>
```

### 4. Qiya lenta · O'rtacha

Kartaning o'ng yuqori burchagida 45 daraja aylantirilgan «YANGI» lentasi bo'lsin: karta `position: relative; overflow: hidden`, lenta absolute, kengligi 120px, `transform: rotate(45deg)`, burchakka to'g'ri kelishi uchun `top: 16px; right: -30px;`.

```solution html
<style>
  .karta { position: relative; overflow: hidden; width: 220px; height: 120px; padding: 14px; box-sizing: border-box; border: 1px solid #e2e8f0; border-radius: 10px; font-family: Arial; }
  .lenta { position: absolute; top: 16px; right: -30px; width: 120px; padding: 4px 0; background: #dc2626; color: white; text-align: center; font-size: 12px; font-weight: bold; transform: rotate(45deg); }
</style>
<div class="karta">
  <span class="lenta">YANGI</span>
  <h3 style="margin: 0;">CSS kursi</h3>
</div>
```

### 5. Soat · Qiyin

Doira shaklidagi soat siferblati yasang (160×160px). Ichida uchta mil: soat mili (50px, qalin), daqiqa mili (65px), soniya mili (70px, qizil, ingichka). Hammasi absolute, pastki uchi markazda turishi uchun `left: 50%; bottom: 50%;` va `transform-origin: bottom center`. Vaqtni 3:40:15 qilib ko'rsating: soat mili `rotate(110deg)`, daqiqa `rotate(240deg)`, soniya `rotate(90deg)`. Milni kengligining yarmicha chapga surish uchun `translateX(-50%)` ni `rotate` dan oldin yozing.

```solution html
<style>
  .soat { position: relative; width: 160px; height: 160px; border-radius: 50%; border: 6px solid #0f172a; background: white; box-sizing: border-box; }
  .mil { position: absolute; left: 50%; bottom: 50%; transform-origin: bottom center; border-radius: 3px; }
  .s { width: 6px; height: 50px; background: #0f172a; transform: translateX(-50%) rotate(110deg); }
  .d { width: 4px; height: 65px; background: #334155; transform: translateX(-50%) rotate(240deg); }
  .sn { width: 2px; height: 70px; background: #dc2626; transform: translateX(-50%) rotate(90deg); }
  .markaz { position: absolute; top: 50%; left: 50%; width: 12px; height: 12px; border-radius: 50%; background: #dc2626; transform: translate(-50%, -50%); }
</style>
<div class="soat" role="img" aria-label="Soat 3:40:15">
  <div class="mil s"></div>
  <div class="mil d"></div>
  <div class="mil sn"></div>
  <div class="markaz"></div>
</div>
```
