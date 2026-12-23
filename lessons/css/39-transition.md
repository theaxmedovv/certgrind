---
title: Transition — silliq o'tishlar
part: advanced
summary: transition nima va qachon ishga tushadi; transition-property, transition-duration, transition-delay, transition-timing-function; qisqa yozuv; bir nechta xususiyatga har xil vaqt; ease, linear, ease-in, ease-out, ease-in-out, cubic-bezier(), steps(); qaysi xususiyatlar animatsiyalanadi; transform va opacity tez ishlashi
minutes: 25
w3s: css3_transitions css3_transitions_timing
---

Odatda xususiyat o'zgarganda (masalan, hover'da fon rangi) o'zgarish **bir zumda** bo'ladi. `transition` esa bu o'zgarishni ma'lum vaqt ichida silliq bajaradi: rang asta-sekin almashadi, blok asta kattalashadi. Transition o'z-o'zidan ishga tushmaydi — u faqat qiymat o'zgarganda (hover, focus, class almashishi) ikki holat orasidagi yo'lni chizadi.

## Qoidalar

1. `transition` **asl** holatga (masalan, `.tugma` ga) yoziladi, `:hover` ga emas — shunda kirishda ham, chiqishda ham silliq bo'ladi.
2. `transition-property` — qaysi xususiyat (`background-color`, `transform`, `all`); `transition-duration` — qancha vaqt (`0.3s` yoki `300ms`). Davomiylik berilmasa (standart `0s`), transition ishlamaydi.
3. `transition-delay` — qancha kutib boshlash; `transition-timing-function` — tezlik egri chizig'i.
4. Qisqa yozuv: `transition: xususiyat davomiylik egri kechikish;` — masalan, `transition: transform 0.3s ease-out 0.1s;`.
5. Bir nechta xususiyat vergul bilan: `transition: background-color 0.3s, transform 0.5s;`.
6. Egri chiziqlar: `ease` (standart — sekin boshlanib, tezlashib, sekin tugaydi), `linear` (bir xil tezlik), `ease-in` (sekin boshlanadi), `ease-out` (sekin tugaydi), `ease-in-out`, `cubic-bezier(...)` (o'zingizniki), `steps(n)` (zinapoya, sakrab).
7. Faqat oraliq qiymati bor xususiyatlar silliq o'tadi: rang, o'lcham, `opacity`, `transform`. `display: none` ↔ `block` silliq o'tmaydi. Eng tez va silliq ishlaydiganlari — `transform` va `opacity`.

## Oddiy transition

```html
<style>
  .t { padding: 10px 20px; margin: 6px; border: none; border-radius: 8px; background: #2563eb; color: white; font: 15px Arial; }
  .t:hover { background: #dc2626; }
  .silliq { transition: background-color 0.4s; }
  .sekin { transition: background-color 1.5s; }
  .kechik { transition: background-color 0.4s 0.6s; }
</style>
<button class="t" type="button">transition yo'q</button>
<button class="t silliq" type="button">0.4s</button>
<button class="t sekin" type="button">1.5s</button>
<button class="t kechik" type="button">0.6s kutib</button>
```

* birinchi tugmada rang darhol almashadi;
* qolganlarida rang silliq o'tadi; `transition` asl holatda yozilgani uchun sichqoncha chiqib ketganda ham orqaga silliq qaytadi;
* oxirgisi 0.6 soniya kutib, keyin o'zgaradi.

## Bir nechta xususiyat

```html
<style>
  .quti { width: 100px; height: 100px; background: #22c55e; border-radius: 8px; font: 12px Arial; color: white; display: flex; align-items: center; justify-content: center;
          transition: width 0.5s, background-color 1s, border-radius 0.5s 0.5s, transform 0.5s; }
  .quti:hover { width: 220px; background: #7c3aed; border-radius: 50px; transform: rotate(5deg); }
</style>
<div class="quti">Ustiga keling</div>
```

* kenglik va burilish — 0.5 soniyada, rang — 1 soniyada;
* burchaklar faqat 0.5 soniyadan keyin yumaloqlana boshlaydi — o'zgarishlar ketma-ket bo'ldi;
* `transition: all 0.5s` ham yozish mumkin, lekin keraksiz xususiyatlarni ham animatsiya qiladi — aniq ro'yxat yaxshiroq.

## Tezlik egri chiziqlari

Yo'lakning ustiga keling — hamma sharlar bir vaqtda, bir xil davomiylikda yuguradi:

```html
<style>
  .yolak { padding: 6px 0; border: 1px solid #e2e8f0; border-radius: 8px; font: 11px Arial; }
  .qator { position: relative; height: 24px; margin: 4px 8px; }
  .shar { position: absolute; left: 0; top: 2px; width: 20px; height: 20px; border-radius: 50%; background: #f97316; transition: left 2s; }
  .qator span { position: absolute; right: 0; top: 4px; color: #64748b; }
  .yolak:hover .shar { left: calc(100% - 120px); }
</style>
<div class="yolak">
  <div class="qator"><div class="shar" style="transition-timing-function: ease;"></div><span>ease</span></div>
  <div class="qator"><div class="shar" style="transition-timing-function: linear;"></div><span>linear</span></div>
  <div class="qator"><div class="shar" style="transition-timing-function: ease-in;"></div><span>ease-in</span></div>
  <div class="qator"><div class="shar" style="transition-timing-function: ease-out;"></div><span>ease-out</span></div>
  <div class="qator"><div class="shar" style="transition-timing-function: ease-in-out;"></div><span>ease-in-out</span></div>
  <div class="qator"><div class="shar" style="transition-timing-function: cubic-bezier(0.68, -0.6, 0.32, 1.6);"></div><span>cubic-bezier</span></div>
  <div class="qator"><div class="shar" style="transition-timing-function: steps(5);"></div><span>steps(5)</span></div>
</div>
```

* hammasi 2 soniyada manzilga yetadi, lekin yo'l bo'yi tezligi har xil;
* `cubic-bezier(0.68, -0.6, 0.32, 1.6)` — orqaga chekinib, manzildan o'tib ketib, qaytib keladi («prujina» effekti);
* `steps(5)` — beshta sakrash bilan harakatlanadi.

Qaysi birini tanlash: elementlar paydo bo'lishi uchun `ease-out`, yo'qolishi uchun `ease-in`, joy almashishi uchun `ease-in-out`, aylanish va progress uchun `linear`.

## Real misollar

```html
<style>
  .menyu a { position: relative; display: inline-block; margin-right: 16px; padding: 4px 0; color: #0f172a; text-decoration: none; font: 16px Arial; }
  .menyu a::after { content: ""; position: absolute; left: 0; bottom: 0; width: 100%; height: 2px; background: #2563eb;
                    transform: scaleX(0); transform-origin: left; transition: transform 0.3s ease-out; }
  .menyu a:hover::after { transform: scaleX(1); }
  .maydon { padding: 8px 10px; border: 2px solid #cbd5e1; border-radius: 6px; outline: none; transition: border-color 0.2s, box-shadow 0.2s; }
  .maydon:focus { border-color: #2563eb; box-shadow: 0 0 0 4px rgba(37, 99, 235, 0.2); }
</style>
<nav class="menyu"><a href="#">Bosh sahifa</a><a href="#">Darslar</a><a href="#">Aloqa</a></nav>
<p><input class="maydon" type="text" placeholder="Bosib ko'ring" aria-label="Misol maydon"></p>
```

* menyu havolasi ostidagi chiziq chapdan o'ngga «chizilib» chiqadi — `scaleX(0)` dan `scaleX(1)` ga;
* maydon fokusda chegara rangi va atrofidagi halqa silliq paydo bo'ladi.

## Nima qilish kerak

1. Har bir hover va focus effektiga qisqa `transition` (0.15–0.3s) qo'shing — interfeys «tirik» ko'rinadi.
2. `transition` ni asl holatga yozing, `:hover` ga emas.
3. `all` o'rniga aniq xususiyatlarni sanab o'ting.
4. Joyni o'zgartirish uchun `left`/`width` o'rniga `transform`, ko'rinish uchun `opacity` ishlating.
5. 0.5 soniyadan uzun transitionlardan qoching — foydalanuvchi kutib qoladi.

## O'zingizni tekshiring

```quiz
? Sichqoncha chiqib ketganda ham orqaga silliq qaytishi uchun `transition` qayerga yoziladi?
- Faqat `:hover` qoidasiga
+ Elementning asl qoidasiga
- `:active` ga
- `body` ga

? `transition: color;` (davomiyliksiz) nima qiladi?
- Rang 1 soniyada o'zgaradi
+ Hech narsa — standart davomiylik 0s
- Xato beradi va sahifa ochilmaydi
- Rang darhol 2 marta o'zgaradi

? `transition: transform 0.3s ease-out 0.2s;` da `0.2s` nima?
- Davomiylik
+ Kechikish (delay)
- Tezlik
- Takrorlanish soni

? Qaysi xususiyat silliq o'tmaydi?
- `opacity`
- `background-color`
+ `display`
- `transform`

? Bir xil tezlikda harakat uchun qaysi egri chiziq?
- ease
+ linear
- ease-in-out
- steps(1)
```

## Topshiriqlar

### 1. Silliq tugma · Oson

Tugma hover'da fon rangini `#0ea5e9` dan `#0369a1` ga 0.3 soniyada silliq o'zgartirsin.

```solution html
<style>
  .tugma { padding: 10px 20px; border: none; border-radius: 6px; background: #0ea5e9; color: white; transition: background-color 0.3s; }
  .tugma:hover { background: #0369a1; }
</style>
<button class="tugma" type="button">Yuborish</button>
```

### 2. Paydo bo'luvchi matn · Oson

Kartada izoh matni yashirin (`opacity: 0`), karta ustiga kelganda 0.4 soniyada paydo bo'lsin (`opacity: 1`).

```solution html
<style>
  .karta { width: 200px; padding: 14px; border: 1px solid #e2e8f0; border-radius: 8px; }
  .izoh { opacity: 0; transition: opacity 0.4s; color: #475569; }
  .karta:hover .izoh { opacity: 1; }
</style>
<div class="karta">
  <h3>Python</h3>
  <p class="izoh">22 ta dars, misollar bilan</p>
</div>
```

### 3. Ikki bosqichli effekt · O'rtacha

Blok hover'da avval kengaysin (0.4s), keyin rangini o'zgartirsin (0.4s, 0.4s kechikish bilan). Chiqishda ham silliq qaytsin.

```solution html
<style>
  .blok { width: 100px; height: 60px; background: #f59e0b; transition: width 0.4s, background-color 0.4s 0.4s; }
  .blok:hover { width: 240px; background: #dc2626; }
</style>
<div class="blok"></div>
```

### 4. Chizilib chiqadigan chiziq · O'rtacha

Havola ostidagi chiziq markazdan ikki tomonga chizilib chiqsin: `::after` bilan, `transform: scaleX(0)` dan `scaleX(1)` ga, `transform-origin: center`, 0.3s.

```solution html
<style>
  a { position: relative; color: #0f172a; text-decoration: none; font: 18px Arial; }
  a::after { content: ""; position: absolute; left: 0; bottom: -3px; width: 100%; height: 2px; background: #16a34a; transform: scaleX(0); transform-origin: center; transition: transform 0.3s; }
  a:hover::after { transform: scaleX(1); }
</style>
<a href="#">Batafsil o'qish</a>
```

### 5. Ochiladigan yon menyu · Qiyin

Ekranning chap tomonida yashirin menyu bo'lsin: kengligi 200px, `transform: translateX(-180px)` bilan faqat 20px li chekkasi ko'rinib turadi. Menyuga kelganda `translateX(0)` bilan 0.35 soniyada `ease-out` bo'lib to'liq chiqsin. Menyu ichidagi havolalar hover'da fon rangi 0.2 soniyada o'zgarsin. Menyu soyasi ham chiqqanda kattalashsin.

```solution html
<style>
  .sahna { position: relative; height: 220px; overflow: hidden; border: 1px solid #e2e8f0; font-family: Arial; }
  .menyu { position: absolute; top: 0; left: 0; bottom: 0; width: 200px; background: #1e293b; transform: translateX(-180px);
           box-shadow: 2px 0 4px rgba(0, 0, 0, 0.1); transition: transform 0.35s ease-out, box-shadow 0.35s; }
  .menyu:hover { transform: translateX(0); box-shadow: 6px 0 20px rgba(0, 0, 0, 0.3); }
  .menyu a { display: block; padding: 12px 16px; color: #e2e8f0; text-decoration: none; transition: background-color 0.2s; }
  .menyu a:hover { background: #334155; }
  .kontent { padding: 16px 16px 16px 40px; }
</style>
<div class="sahna">
  <nav class="menyu">
    <a href="#">Bosh sahifa</a>
    <a href="#">Darslar</a>
    <a href="#">Natijalar</a>
  </nav>
  <div class="kontent">Chap chekkaga sichqonchani olib boring.</div>
</div>
```
