---
title: CSS ranglari — nom, RGB, HEX, HSL
part: asoslar
summary: color, background-color, border-color; rang nomlari; rgb() va rgba(), yangi yozuv rgb(255 0 0 / 50%); HEX — 6, 3 va 8 belgili; hsl() va hsla(); rang tusi, to'yinganlik va yorug'lik bilan ishlash
minutes: 25
w3s: css_colors css_colors_rgb css_colors_hex css_colors_hsl
---

CSS'da rang matnga, fonga, chegaraga, soyaga va boshqa ko'p narsaga beriladi. Rangni to'rt xil yozish mumkin: nomi, RGB, HEX va HSL bilan. To'rttasi ham bir xil natija beradi — farqi qulaylikda.

## Qoidalar

1. Matn rangi — `color`, fon — `background-color`, chegara — `border-color` (yoki `border` ichida).
2. Rang nomi: `red`, `tomato`, `steelblue` — brauzerlar 140 ta nomni taniydi.
3. RGB: `rgb(qizil, yashil, ko'k)`, har biri 0–255. Shaffoflik bilan: `rgba(255, 0, 0, 0.5)` yoki yangi yozuvda `rgb(255 0 0 / 50%)`.
4. HEX: `#rrggbb` — har juftlik 00–ff. Qisqa yozuv `#f00` = `#ff0000`. Shaffoflik bilan 8 belgi: `#ff000080`.
5. HSL: `hsl(tus, to'yinganlik%, yorug'lik%)` — tus 0–360. Bitta rangning och-to'q turlarini yorug'likni o'zgartirib olish qulay.
6. Saytda bir nechta asosiy rang tanlang va ularni hamma joyda bir xil yozing — HEX ko'rinishi eng keng tarqalgan.

## Rang qayerga beriladi

```html
<style>
  .namuna {
    color: white;
    background-color: tomato;
    border: 4px solid darkred;
    padding: 10px;
  }
</style>
<h2 style="color: dodgerblue;">Matn rangi — dodgerblue</h2>
<p style="background-color: gold;">Fon rangi — gold</p>
<p style="border: 3px solid mediumseagreen; padding: 6px;">Chegara rangi — mediumseagreen</p>
<p class="namuna">Uchalasi birga: oq matn, tomato fon, to'q qizil chegara</p>
```

## RGB va RGBA

Ekran rangni uch xil yorug'likdan yig'adi: qizil (R), yashil (G), ko'k (B). Har birining kuchi 0 dan 255 gacha — jami 16 milliondan ortiq rang:

```html
<style>
  .r { padding: 6px; margin: 4px 0; }
</style>
<p class="r" style="background-color: rgb(255, 0, 0);">rgb(255, 0, 0) — faqat qizil</p>
<p class="r" style="background-color: rgb(255, 165, 0);">rgb(255, 165, 0) — qizil + yashilning bir qismi = to'q sariq</p>
<p class="r" style="background-color: rgb(106, 90, 205); color: white;">rgb(106, 90, 205) — slateblue</p>
<p class="r" style="background-color: rgb(60, 60, 60); color: white;">rgb(60, 60, 60) — teng qiymatlar: to'q kulrang</p>
<p class="r" style="background-color: rgb(240, 240, 240);">rgb(240, 240, 240) — och kulrang</p>
```

Shaffoflik (alpha) to'rtinchi qiymat: 0.0 — butunlay shaffof, 1.0 — to'q. Orqadagi narsa shaffof rang orqali ko'rinadi:

```html
<div style="background-color: #1e293b; padding: 10px;">
  <p style="background-color: rgba(255, 99, 71, 1); padding: 6px;">rgba(..., 1)</p>
  <p style="background-color: rgba(255, 99, 71, 0.6); padding: 6px;">rgba(..., 0.6)</p>
  <p style="background-color: rgba(255, 99, 71, 0.3); padding: 6px; color: white;">rgba(..., 0.3)</p>
  <p style="background-color: rgb(255 99 71 / 30%); padding: 6px; color: white;">rgb(255 99 71 / 30%) — yangi yozuv, natija bir xil</p>
</div>
```

Yangi yozuvda qiymatlar vergulsiz, shaffoflik `/` dan keyin yoziladi. Hozirgi hamma brauzerlar ikkalasini ham tushunadi.

## HEX

HEX — RGB ning o'n oltilik yozuvi: `#` dan keyin uch juft belgi. O'n oltilik sanoqda 0–9 va a–f ishlatiladi: `00` = 0, `80` = 128, `ff` = 255.

| HEX | RGB | Rang |
|---|---|---|
| `#ff0000` | `rgb(255, 0, 0)` | Qizil |
| `#00ff00` | `rgb(0, 255, 0)` | Yashil |
| `#0000ff` | `rgb(0, 0, 255)` | Ko'k |
| `#ffffff` | `rgb(255, 255, 255)` | Oq |
| `#000000` | `rgb(0, 0, 0)` | Qora |
| `#808080` | `rgb(128, 128, 128)` | Kulrang |

```html
<style>
  .h { padding: 6px; margin: 4px 0; }
</style>
<p class="h" style="background-color: #2563eb; color: #fff;">#2563eb — ko'k, matni #fff</p>
<p class="h" style="background-color: #f59e0b;">#f59e0b — to'q sariq</p>
<p class="h" style="background-color: #f0f;">#f0f — qisqa yozuv, #ff00ff bilan bir xil</p>
<p class="h" style="background-color: #2563eb80;">#2563eb80 — 8 belgi: oxirgi 80 — 50% shaffof</p>
```

* 3 belgili qisqa yozuv faqat har bir juftlik bir xil belgidan iborat bo'lsa ishlaydi: `#aabbcc` → `#abc`;
* 8 belgili yozuvda oxirgi juftlik — shaffoflik: `ff` — to'q, `80` — yarim, `00` — shaffof.

## HSL va HSLA

HSL rangni uchta tushunarli qiymat bilan beradi:

* **tus** (hue) — rang doirasidagi burchak: 0 qizil, 60 sariq, 120 yashil, 180 moviy, 240 ko'k, 300 binafsha;
* **to'yinganlik** (saturation) — 0% kulrang, 100% to'liq rang;
* **yorug'lik** (lightness) — 0% qora, 50% oddiy rang, 100% oq.

```html
<style>
  .s { padding: 6px; margin: 3px 0; }
</style>
<p class="s" style="background-color: hsl(0, 100%, 50%);">hsl(0, 100%, 50%)</p>
<p class="s" style="background-color: hsl(60, 100%, 50%);">hsl(60, 100%, 50%)</p>
<p class="s" style="background-color: hsl(120, 100%, 40%);">hsl(120, 100%, 40%)</p>
<p class="s" style="background-color: hsl(240, 100%, 60%); color: white;">hsl(240, 100%, 60%)</p>
<p class="s" style="background-color: hsl(300, 76%, 72%);">hsl(300, 76%, 72%)</p>
```

Bitta tusning to'yinganlik va yorug'ligini o'zgartirib, butun palitra olinadi:

```html
<style>
  .pal { display: flex; }
  .pal div { flex: 1; padding: 20px 0; text-align: center; font-size: 12px; }
</style>
<div class="pal">
  <div style="background-color: hsl(210, 80%, 20%); color: white;">20%</div>
  <div style="background-color: hsl(210, 80%, 35%); color: white;">35%</div>
  <div style="background-color: hsl(210, 80%, 50%); color: white;">50%</div>
  <div style="background-color: hsl(210, 80%, 70%);">70%</div>
  <div style="background-color: hsl(210, 80%, 90%);">90%</div>
</div>
<div class="pal">
  <div style="background-color: hsl(210, 0%, 50%);">0%</div>
  <div style="background-color: hsl(210, 25%, 50%);">25%</div>
  <div style="background-color: hsl(210, 50%, 50%);">50%</div>
  <div style="background-color: hsl(210, 75%, 50%);">75%</div>
  <div style="background-color: hsl(210, 100%, 50%);">100%</div>
</div>
```

* birinchi qator — yorug'lik o'zgaradi (to'qdan ochga);
* ikkinchi qator — to'yinganlik o'zgaradi (kulrangdan to'liq rangga).

Shaffoflik: `hsla(210, 80%, 50%, 0.4)` yoki `hsl(210 80% 50% / 40%)`.

## Nima qilish kerak

1. Saytingiz uchun 3 ta rang tanlang: asosiy (masalan, ko'k), qo'shimcha (masalan, to'q sariq) va matn rangi.
2. Ularni `style.css` boshida izohda HEX ko'rinishida yozib qo'ying.
3. Asosiy rangning HSL ko'rinishini toping va undan och fon rangi (yorug'lik 95%) yasang.
4. Yarim shaffof fonli blok qiling: rasm yoki rangli fon ustida `rgba` yoki 8 belgili HEX bilan.
5. **F12** da rang kvadratchasini **Shift** bilan bosing — rang yozuvi HEX, RGB va HSL o'rtasida almashadi.

## O'zingizni tekshiring

```quiz
? Fon rangini beradigan xususiyat qaysi?
- `color`
+ `background-color`
- `bg-color`
- `fill`

? `#000000` qaysi rang?
+ Qora
- Oq
- Qizil
- Kulrang

? `rgba(0, 0, 255, 0.5)` qanday rang?
- To'q ko'k
+ Yarim shaffof ko'k
- Yarim shaffof qizil
- Kulrang

? `#abc` qisqa yozuvining to'liq ko'rinishi?
- `#abc000`
- `#a0b0c0`
+ `#aabbcc`
- `#abcabc`

? HSL'da yorug'lik 100% bo'lsa qanday rang chiqadi?
- Qora
+ Oq
- To'liq to'yingan rang
- Kulrang

? `hsl(120, 100%, 50%)` qaysi rang?
- Qizil
+ Yashil
- Ko'k
- Sariq
```

## Topshiriqlar

### 1. Bir rang — to'rt yozuv · Oson

To'q sariq rangni to'rt xil yozing: `orange`, `rgb(255, 165, 0)`, `#ffa500`, `hsl(39, 100%, 50%)`. Har biri alohida paragrafning foni bo'lsin.

```solution html
<p style="background-color: orange;">orange</p>
<p style="background-color: rgb(255, 165, 0);">rgb(255, 165, 0)</p>
<p style="background-color: #ffa500;">#ffa500</p>
<p style="background-color: hsl(39, 100%, 50%);">hsl(39, 100%, 50%)</p>
```

### 2. Xabar bloklari · Oson

Uchta xabar bloki yozing (`class` bilan): muvaffaqiyat (matn `#166534`, fon `#dcfce7`), ogohlantirish (matn `#854d0e`, fon `#fef9c3`), xato (matn `#991b1b`, fon `#fee2e2`). Har birida o'z matn rangidagi 1px chegara.

```solution html
<style>
  .xabar { padding: 10px; margin-bottom: 6px; }
  .ok { color: #166534; background-color: #dcfce7; border: 1px solid #166534; }
  .ogoh { color: #854d0e; background-color: #fef9c3; border: 1px solid #854d0e; }
  .xato { color: #991b1b; background-color: #fee2e2; border: 1px solid #991b1b; }
</style>
<p class="xabar ok">Ma'lumotlar saqlandi.</p>
<p class="xabar ogoh">Parol tez orada eskiradi.</p>
<p class="xabar xato">Email noto'g'ri yozilgan.</p>
```

### 3. Shaffof qatlam · O'rtacha

To'q ko'k (`#1e3a8a`) fonli div yasang. Uning ichida uchta oq blok: shaffoflik 100%, 60% va 20%. Birinchisini `rgba`, ikkinchisini yangi `rgb(... / ...)` yozuvida, uchinchisini 8 belgili HEX bilan yozing.

```solution html
<div style="background-color: #1e3a8a; padding: 12px;">
  <p style="background-color: rgba(255, 255, 255, 1); padding: 8px;">100%</p>
  <p style="background-color: rgb(255 255 255 / 60%); padding: 8px;">60%</p>
  <p style="background-color: #ffffff33; padding: 8px; color: white;">20%</p>
</div>
```

### 4. HSL palitra · O'rtacha

Yashil (tus 145) palitra yasang: flex qatorda 5 ta blok, yorug'lik 25%, 40%, 55%, 70%, 85%, to'yinganlik 60%. To'q bloklarda matn oq.

```solution html
<style>
  .p { display: flex; }
  .p div { flex: 1; padding: 18px 0; text-align: center; }
</style>
<div class="p">
  <div style="background-color: hsl(145, 60%, 25%); color: white;">25%</div>
  <div style="background-color: hsl(145, 60%, 40%); color: white;">40%</div>
  <div style="background-color: hsl(145, 60%, 55%);">55%</div>
  <div style="background-color: hsl(145, 60%, 70%);">70%</div>
  <div style="background-color: hsl(145, 60%, 85%);">85%</div>
</div>
```

### 5. Rang mavzusi · Qiyin

Kichik sahifa uchun rang mavzusi yozing. Hamma ranglar bitta tusdan (masalan, 260 — binafsha) HSL bilan olinsin:

* `body` foni — juda och (yorug'lik 97%);
* sarlavha `h1` rangi — to'q (25%);
* `.karta` — oq fon, chegara 1px och rang (85%), padding 12px;
* `.tugma` — fon 50%, matn oq, sichqoncha ustida (`:hover`) — 40%;
* `.izoh` — kulrangroq: to'yinganlik 15%, yorug'lik 45%.

```solution html
<style>
  body { background-color: hsl(260, 60%, 97%); font-family: Arial; }
  h1 { color: hsl(260, 60%, 25%); }
  .karta { background-color: white; border: 1px solid hsl(260, 60%, 85%); padding: 12px; }
  .tugma { background-color: hsl(260, 60%, 50%); color: white; border: none; padding: 8px 14px; }
  .tugma:hover { background-color: hsl(260, 60%, 40%); }
  .izoh { color: hsl(260, 15%, 45%); }
</style>
<h1>Binafsha mavzu</h1>
<div class="karta">
  <p>Bu kartadagi hamma ranglar bitta tusdan olingan.</p>
  <p class="izoh">Izoh matni kulrangroq.</p>
  <button type="button" class="tugma">Davom etish</button>
</div>
```
