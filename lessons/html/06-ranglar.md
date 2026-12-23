---
title: Ranglar — nom, RGB, HEX va HSL
part: asoslar
summary: Rang nomlari, fon, matn va chegara rangi; RGB va RGBA, HEX, HSL va HSLA; shaffoflik; kulrang ranglar
minutes: 25
w3s: html_colors html_colors_rgb html_colors_hex html_colors_hsl
---

HTML'da rang to'rt xil yoziladi: nomi bilan (`red`), RGB (`rgb(255, 0, 0)`), HEX (`#ff0000`) va HSL (`hsl(0, 100%, 50%)`). To'rttasi ham bir xil qizil rangni beradi.

## Qoidalar

1. Rang matnga (`color`), fonga (`background-color`) va chegaraga (`border`) beriladi.
2. Brauzerlar 140 ta rang nomini taniydi: `red`, `blue`, `tomato`, `orange`, `dodgerblue` va boshqalar.
3. RGB: `rgb(qizil, yashil, ko'k)`, har bir qiymat 0 dan 255 gacha.
4. HEX: `#rrggbb` — har bir rang ikki xonali o'n oltilik son, `00` dan `ff` gacha.
5. HSL: `hsl(rang tusi, to'yinganlik, yorug'lik)` — tus 0–360 gradus, qolgan ikkitasi foizda.
6. Shaffoflik uchun to'rtinchi qiymat qo'shiladi: `rgba(255, 0, 0, 0.5)` yoki `hsla(0, 100%, 50%, 0.5)`. 0 — butunlay shaffof, 1 — butunlay to'q.

## Rang nomlari, fon, matn va chegara

```html
<h1 style="background-color: dodgerblue; color: white;">Sarlavha</h1>
<p style="background-color: tomato;">Fon rangi — tomato.</p>
<p style="color: mediumseagreen;">Matn rangi — mediumseagreen.</p>
<p style="border: 3px solid violet;">Chegara rangi — violet.</p>
<p style="background-color: orange; border: 3px solid slateblue;">Fon va chegara birga.</p>
```

Bu yerda:

* `background-color` — element foni;
* `color` — matn rangi;
* `border: 3px solid violet` — 3 piksel qalinlikdagi to'g'ri chiziqli chegara, rangi violet.

## RGB va RGBA

Ekrandagi har bir rang uchta yorug'likdan iborat: qizil (**R**ed), yashil (**G**reen), ko'k (**B**lue). Har birining kuchi 0 dan 255 gacha:

```html
<p style="background-color: rgb(255, 0, 0);">rgb(255, 0, 0) — qizil</p>
<p style="background-color: rgb(0, 255, 0);">rgb(0, 255, 0) — yashil</p>
<p style="background-color: rgb(0, 0, 255); color: white;">rgb(0, 0, 255) — ko'k</p>
<p style="background-color: rgb(0, 0, 0); color: white;">rgb(0, 0, 0) — qora</p>
<p style="background-color: rgb(255, 255, 255); border: 1px solid gray;">rgb(255, 255, 255) — oq</p>
<p style="background-color: rgb(128, 128, 128);">rgb(128, 128, 128) — kulrang</p>
```

* uchala qiymat 0 bo'lsa — qora, uchalasi 255 bo'lsa — oq;
* uchala qiymat teng bo'lsa — kulrang (masalan, 60, 128, 200).

RGBA — oxiriga shaffoflik (alpha) qo'shilgan RGB:

```html
<p style="background-color: rgba(255, 99, 71, 1);">alpha = 1 — to'q</p>
<p style="background-color: rgba(255, 99, 71, 0.6);">alpha = 0.6</p>
<p style="background-color: rgba(255, 99, 71, 0.2);">alpha = 0.2 — deyarli shaffof</p>
```

## HEX

HEX rang `#` belgisi va 6 ta belgidan iborat: `#rrggbb`. Har ikki belgi bitta rangning kuchi: `00` — eng kuchsiz, `ff` — eng kuchli (o'n oltilik sanoq: 0–9 va a–f).

```html
<p style="background-color: #ff0000;">#ff0000 — qizil</p>
<p style="background-color: #00ff00;">#00ff00 — yashil</p>
<p style="background-color: #0000ff; color: #ffffff;">#0000ff — ko'k, matni #ffffff (oq)</p>
<p style="background-color: #ffa500;">#ffa500 — to'q sariq</p>
<p style="background-color: #3c3c3c; color: #f0f0f0;">#3c3c3c — to'q kulrang</p>
```

Qisqa yozuv: har bir juftlik bir xil belgidan iborat bo'lsa, 3 ta belgi yetadi: `#ff0000` = `#f00`, `#ffffff` = `#fff`.

## HSL va HSLA

HSL — rangni odamga tushunarli qilib yozish usuli:

* **H**ue (tus) — rang doirasidagi burchak: 0 — qizil, 120 — yashil, 240 — ko'k;
* **S**aturation (to'yinganlik) — 0% kulrang, 100% to'liq rang;
* **L**ightness (yorug'lik) — 0% qora, 50% oddiy, 100% oq.

```html
<p style="background-color: hsl(0, 100%, 50%);">hsl(0, 100%, 50%) — qizil</p>
<p style="background-color: hsl(120, 100%, 50%);">hsl(120, 100%, 50%) — yashil</p>
<p style="background-color: hsl(240, 100%, 50%); color: white;">hsl(240, 100%, 50%) — ko'k</p>
<p style="background-color: hsl(240, 100%, 80%);">yorug'lik 80% — och ko'k</p>
<p style="background-color: hsl(240, 30%, 50%); color: white;">to'yinganlik 30% — xira ko'k</p>
<p style="background-color: hsla(240, 100%, 50%, 0.3);">hsla — 0.3 shaffoflik</p>
```

HSL'ning qulayligi: bitta rangning och va to'q turlarini faqat yorug'lik qiymatini o'zgartirib olish mumkin.

## Nima qilish kerak

1. Sahifangizning asosiy rangini tanlang va uni HEX ko'rinishida yozing (masalan, `#2563eb`).
2. Sarlavhaga shu rangni fon qilib, matnini oq qiling.
3. Paragraflardan biriga `rgba(...)` bilan shaffof fon bering.
4. HSL'da bitta rangning uchta turini yasang: yorug'lik 30%, 50%, 80%.
5. Brauzerda **F12** → elementni tanlang → rang kvadratchasini bosing: rang tanlash oynasi ochiladi. U yerda RGB, HEX va HSL qiymatlarini ko'ring.

## O'zingizni tekshiring

```quiz
? `rgb(0, 0, 0)` qaysi rang?
+ Qora
- Oq
- Qizil
- Kulrang

? HEX'da oq rang qanday yoziladi?
- `#000000`
+ `#ffffff`
- `#ff0000`
- `#0000ff`

? `#f00` qaysi rangning qisqa yozuvi?
+ `#ff0000` — qizil
- `#f00000`
- `#0000ff`
- `#00ff00`

? RGBA'dagi to'rtinchi qiymat nima?
- Qora rang miqdori
+ Shaffoflik: 0 — shaffof, 1 — to'q
- Rang nomi
- Yorug'lik foizi

? HSL'da `hsl(0, 0%, 50%)` qanday rang?
- Qizil
+ Kulrang (to'yinganlik 0%)
- Qora
- Oq

? Uchala RGB qiymati teng bo'lsa, qanday rang chiqadi?
- Har doim qizil
+ Kulrang (yoki qora, oq)
- Yashil
- Ko'k
```

## Topshiriqlar

### 1. Uch xil yozuv · Oson

Bitta qizil rangni uch xil yozing: nomi, RGB va HEX. Har biri alohida paragrafning foni bo'lsin.

```solution html
<p style="background-color: red;">red</p>
<p style="background-color: rgb(255, 0, 0);">rgb(255, 0, 0)</p>
<p style="background-color: #ff0000;">#ff0000</p>
```

### 2. Ogohlantirish · Oson

Ogohlantirish paragrafini yozing: matni to'q qizil (`#b91c1c`), foni och qizil (`#fee2e2`), chegarasi 2px qizil.

```solution html
<p style="color: #b91c1c; background-color: #fee2e2; border: 2px solid red;">Diqqat! Imtihon ertaga.</p>
```

### 3. Kulrang zinapoya · O'rtacha

RGB bilan 5 ta kulrang paragraf yasang: qoradan oqqa qarab. Uchala qiymat teng bo'lsin: 0, 64, 128, 192, 255. Qorong'i fonlarda matn oq bo'lsin.

```solution html
<p style="background-color: rgb(0, 0, 0); color: white;">rgb(0, 0, 0)</p>
<p style="background-color: rgb(64, 64, 64); color: white;">rgb(64, 64, 64)</p>
<p style="background-color: rgb(128, 128, 128);">rgb(128, 128, 128)</p>
<p style="background-color: rgb(192, 192, 192);">rgb(192, 192, 192)</p>
<p style="background-color: rgb(255, 255, 255); border: 1px solid gray;">rgb(255, 255, 255)</p>
```

### 4. Shaffoflik · O'rtacha

Bitta ko'k rangning to'rtta shaffoflik darajasini `rgba` bilan ko'rsating: 1, 0.75, 0.5, 0.25. Har bir paragrafda alpha qiymati yozilsin.

```solution html
<p style="background-color: rgba(37, 99, 235, 1); color: white;">alpha 1</p>
<p style="background-color: rgba(37, 99, 235, 0.75); color: white;">alpha 0.75</p>
<p style="background-color: rgba(37, 99, 235, 0.5);">alpha 0.5</p>
<p style="background-color: rgba(37, 99, 235, 0.25);">alpha 0.25</p>
```

### 5. HSL palitra · Qiyin

HSL yordamida yashil rang palitrasini yasang:

* tus 140 da qolsin;
* yorug'likning 5 ta qiymati: 20%, 35%, 50%, 70%, 90% (to'yinganlik 60%);
* har bir paragrafda HSL qiymati yozilsin;
* to'q fonlarda (20%, 35%) matn oq bo'lsin;
* palitra ustida `h2` sarlavha, uning rangi palitradagi eng to'q rang bo'lsin.

```solution html
<h2 style="color: hsl(140, 60%, 20%);">Yashil palitra</h2>
<p style="background-color: hsl(140, 60%, 20%); color: white;">hsl(140, 60%, 20%)</p>
<p style="background-color: hsl(140, 60%, 35%); color: white;">hsl(140, 60%, 35%)</p>
<p style="background-color: hsl(140, 60%, 50%);">hsl(140, 60%, 50%)</p>
<p style="background-color: hsl(140, 60%, 70%);">hsl(140, 60%, 70%)</p>
<p style="background-color: hsl(140, 60%, 90%);">hsl(140, 60%, 90%)</p>
```
