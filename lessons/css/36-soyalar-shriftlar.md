---
title: Soyalar, matn effektlari va maxsus shriftlar (@font-face)
part: advanced
summary: text-shadow takrori va ko'p qatlamli soyalar; box-shadow — siljish, xiralik, yoyilish, rang, inset; kartalar uchun soya; matn effektlari — text-overflow, word-wrap, word-break, writing-mode; @font-face bilan o'z shrift faylini ulash; font-display
minutes: 30
w3s: css3_shadows css3_shadows_box css3_text_effects css3_fonts
---

Soyalar elementlarga chuqurlik beradi: karta sahifadan «ko'tarilgandek», tugma bosilgandek ko'rinadi. Bu darsda matn va blok soyalari, matnni qisqartirish va burish effektlari hamda o'z shrift faylingizni saytga ulash o'rganiladi.

## Qoidalar

1. `text-shadow: x y xiralik rang;` — matn soyasi. Bir nechta soya vergul bilan.
2. `box-shadow: x y xiralik yoyilish rang;` — blok soyasi. `x`, `y` — siljish (manfiy bo'lishi mumkin), xiralik — qanchalik yoyilib xira bo'lishi, yoyilish (spread) — soya kattaligi.
3. `inset` so'zi soyani elementning **ichiga** tushiradi: `box-shadow: inset 0 2px 4px rgba(0,0,0,0.2);`.
4. Tabiiy soya uchun qora rangni shaffof qiling (`rgba(0, 0, 0, 0.1)`) va bir nechta qatlam ishlating; sof qora (`black`) soya qo'pol ko'rinadi.
5. Matn effektlari: `text-overflow: ellipsis` (16-dars), `overflow-wrap: break-word` — uzun so'zni bo'lish, `word-break: break-all` — istalgan harfda bo'lish, `writing-mode: vertical-rl` — vertikal matn.
6. `@font-face` — o'z shrift faylingizni ulash: shriftga nom (`font-family`) va fayl manzili (`src: url(...) format("woff2")`) beriladi, keyin shu nom oddiy `font-family` da ishlatiladi.
7. Veb uchun eng yaxshi shrift formati — **WOFF2**; `font-display: swap` shrift yuklanguncha matnni zaxira shriftda ko'rsatadi.

## Matn soyasi

```html
<style>
  .t { font: 900 36px Arial; margin: 6px 0; }
</style>
<p class="t" style="text-shadow: 2px 2px 0 #f97316;">Keskin soya</p>
<p class="t" style="color: white; text-shadow: 0 0 4px #2563eb, 0 0 12px #2563eb;">Neon</p>
<p class="t" style="color: #e2e8f0; text-shadow: 1px 1px 0 #94a3b8, 2px 2px 0 #64748b, 3px 3px 0 #475569;">3D qatlamlar</p>
<p class="t" style="color: white; text-shadow: -1px -1px 0 #0f172a, 1px -1px 0 #0f172a, -1px 1px 0 #0f172a, 1px 1px 0 #0f172a;">Kontur</p>
```

* neon — siljishsiz, faqat xiralikli ikki ko'k soya: matn nur sochayotgandek;
* 3D — har bir keyingi soya 1px uzoqroq va to'qroq;
* kontur — to'rt tomonga 1px li soya: oq harflar atrofida qora chegara.

## Blok soyasi

```html
<style>
  .s { display: inline-block; width: 130px; height: 80px; margin: 14px; background: white; border-radius: 10px; font: 11px Arial; padding: 8px; box-sizing: border-box; vertical-align: top; }
</style>
<div style="background: #f1f5f9; padding: 6px;">
  <div class="s" style="box-shadow: 4px 4px 0 #0f172a;">4px 4px 0 — keskin</div>
  <div class="s" style="box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);">0 4px 12px — yumshoq</div>
  <div class="s" style="box-shadow: 0 0 0 4px #93c5fd;">0 0 0 4px — yoyilish: halqa</div>
  <div class="s" style="box-shadow: inset 0 2px 6px rgba(0, 0, 0, 0.25);">inset — ichkarida</div>
  <div class="s" style="box-shadow: 0 1px 2px rgba(0,0,0,0.08), 0 8px 24px rgba(0,0,0,0.12);">ikki qatlam — tabiiy</div>
</div>
```

* xiralik 0 — soya qirralari keskin; xiralik katta — yumshoq;
* yoyilish (4-qiymat) soyani har tomonga kattalashtiradi — xiraliksiz yoyilish chegaraga o'xshash halqa beradi va joy egallamaydi;
* `inset` — element botib turgandek;
* eng tabiiy ko'rinish — kichik aniq soya va katta yumshoq soya birga.

### Ko'tariladigan karta

```html
<style>
  .karta { width: 200px; padding: 16px; background: white; border-radius: 12px; font-family: Arial;
           box-shadow: 0 2px 6px rgba(0, 0, 0, 0.1); transition: box-shadow 0.25s, transform 0.25s; }
  .karta:hover { box-shadow: 0 12px 28px rgba(0, 0, 0, 0.18); transform: translateY(-4px); }
</style>
<div style="background: #f1f5f9; padding: 20px;">
  <div class="karta"><h3 style="margin-top: 0;">Python</h3>Ustiga keling — karta ko'tariladi.</div>
</div>
```

## Matn effektlari

```html
<style>
  .q { width: 220px; border: 1px solid #cbd5e1; padding: 6px; margin: 6px 0; font-family: Arial; }
  .ell { white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  .wrap { overflow-wrap: break-word; }
  .ball { word-break: break-all; }
  .vert { writing-mode: vertical-rl; height: 140px; width: auto; display: inline-block; }
</style>
<div class="q ell">Juda uzun sarlavha, u bitta qatorga sig'maydi va qisqaradi</div>
<div class="q wrap">overflow-wrap: Uzun_so'z_https://maktab.example.uz/darslar/css/soyalar faqat kerak joyda bo'lindi</div>
<div class="q ball">word-break: break-all — har qanday so'z istalgan harfda bo'linadi</div>
<div class="q vert">Vertikal matn</div>
```

* `overflow-wrap: break-word` — faqat sig'magan uzun so'zni bo'ladi;
* `word-break: break-all` — oddiy so'zlarni ham qatorning oxirida bo'lib tashlaydi (o'qish qiyinroq);
* `writing-mode: vertical-rl` — matn tepadan pastga yoziladi (jadval sarlavhalari, bezak yozuvlar uchun).

## Maxsus shriftlar — @font-face

O'z shrift faylingiz bo'lsa (masalan, `fonts/mening-shriftim.woff2`), uni CSS'da shunday ulaysiz:

```css
@font-face {
  font-family: "Mening Shriftim";              /* o'zingiz tanlagan nom */
  src: url("fonts/mening-shriftim.woff2") format("woff2"),
       url("fonts/mening-shriftim.woff") format("woff");
  font-weight: 400;
  font-style: normal;
  font-display: swap;
}

@font-face {
  font-family: "Mening Shriftim";              /* xuddi shu nom — qalin varianti */
  src: url("fonts/mening-shriftim-bold.woff2") format("woff2");
  font-weight: 700;
  font-display: swap;
}

body {
  font-family: "Mening Shriftim", Arial, sans-serif;
}
```

Quyidagi misolda Google Fonts serveridagi shrift fayli to'g'ridan-to'g'ri `@font-face` bilan ulandi:

```html
<style>
  @font-face {
    font-family: "Bezakli";
    src: url("https://fonts.gstatic.com/s/lobster/v30/neILzCirqoswsqX9zoKmMw.woff2") format("woff2");
    font-display: swap;
  }
  .maxsus { font-family: "Bezakli", cursive; font-size: 34px; color: #be123c; margin: 0; }
</style>
<p class="maxsus">O'z shriftim bilan yozilgan</p>
```

* `font-family` ichidagi nomni o'zingiz o'ylab topasiz — keyin aynan shu nom bilan ishlatiladi;
* bir xil nom bilan bir nechta `@font-face` yozib, har biriga `font-weight` berilsa, brauzer `bold` matn uchun qalin faylni o'zi tanlaydi;
* shrift fayli yuklanmasa, ro'yxatdagi zaxira shrift (`cursive`) ishlatiladi. Shriftning litsenziyasi saytda ishlatishga ruxsat berishini tekshiring.

## Nima qilish kerak

1. Kartalarga yumshoq, shaffof soya bering: `0 2px 8px rgba(0, 0, 0, 0.1)`.
2. Hover'da soyani kattalashtirib, elementni «ko'taring».
3. Fokus halqasini `box-shadow: 0 0 0 3px ...` bilan yasash mumkin — u maketni surmaydi.
4. O'z shriftingizni WOFF2 formatida, `font-display: swap` bilan ulang.
5. Uzun havola va so'zlar bo'lishi mumkin bo'lgan joylarga `overflow-wrap: break-word` qo'shing.

## O'zingizni tekshiring

```quiz
? `box-shadow: 0 4px 10px 2px gray;` da `2px` nima?
- Xiralik
+ Yoyilish (spread)
- Pastga siljish
- Chegara qalinligi

? Soyani element ichiga tushirish uchun qaysi so'z yoziladi?
- `inside`
+ `inset`
- `inner`
- `in`

? Tabiiy ko'rinadigan soya uchun qaysi rang yaxshiroq?
- `black`
+ `rgba(0, 0, 0, 0.12)`
- `red`
- `white`

? O'z shrift faylini ulash uchun qaysi qoida ishlatiladi?
- `@import`
+ `@font-face`
- `@media`
- `@keyframes`

? Veb uchun tavsiya etiladigan shrift formati?
- TTF
- EOT
+ WOFF2
- SVG

? Matnni tepadan pastga yozish uchun?
- `text-orientation: down;`
+ `writing-mode: vertical-rl;`
- `transform: vertical;`
- `direction: vertical;`
```

## Topshiriqlar

### 1. Soyali karta · Oson

Oq kartaga yumshoq soya bering (`0 4px 12px rgba(0, 0, 0, 0.12)`), 12px yumaloq burchak, padding 16px. Sahifa foni `#f1f5f9`.

```solution html
<style>
  body { background: #f1f5f9; }
  .karta { width: 240px; padding: 16px; background: white; border-radius: 12px; box-shadow: 0 4px 12px rgba(0, 0, 0, 0.12); }
</style>
<div class="karta">Soyali karta</div>
```

### 2. Neon sarlavha · Oson

To'q fon (`#0f172a`) ustida oq sarlavha yozing va unga ikki qatlamli pushti (`#ec4899`) neon soya bering: `0 0 5px` va `0 0 15px`.

```solution html
<style>
  .fon { background: #0f172a; padding: 20px; text-align: center; }
  h1 { color: white; margin: 0; text-shadow: 0 0 5px #ec4899, 0 0 15px #ec4899; }
</style>
<div class="fon"><h1>NEON</h1></div>
```

### 3. Bosiladigan tugma · O'rtacha

Tugma yasang: odatda pastida keskin soya (`0 4px 0 #1e40af`), bosilganda (`:active`) soya yo'qoladi va tugma 4px pastga tushadi (`transform: translateY(4px)`) — go'yo haqiqiy tugma bosilgandek.

```solution html
<style>
  .tugma { padding: 12px 24px; border: none; border-radius: 8px; background: #3b82f6; color: white; font: bold 16px Arial; box-shadow: 0 4px 0 #1e40af; }
  .tugma:active { box-shadow: none; transform: translateY(4px); }
</style>
<button class="tugma" type="button">Bos</button>
```

### 4. Vertikal yorliq · O'rtacha

Jadval yonida turadigan vertikal yorliq yasang: `writing-mode: vertical-rl`, fon to'q yashil, oq matn, padding 10px 6px, matn markazda. Yonida (flex qatorda) oddiy blok.

```solution html
<style>
  .qator { display: flex; gap: 8px; font-family: Arial; }
  .yorliq { writing-mode: vertical-rl; background: #065f46; color: white; padding: 10px 6px; text-align: center; border-radius: 6px; }
  .blok { flex: 1; padding: 12px; border: 1px solid #d1fae5; border-radius: 6px; }
</style>
<div class="qator">
  <div class="yorliq">BAHOLAR</div>
  <div class="blok">Bu yerda baholar jadvali bo'ladi.</div>
</div>
```

### 5. Chuqurlikdagi interfeys · Qiyin

Kichik sozlamalar paneli yasang: tashqi panel — ko'tarilgan (ikki qatlamli tashqi soya), ichida «botgan» qidiruv maydoni (`inset` soya, chegarasiz), uchta karta (har biri hover'da soyasi kattalashib 3px ko'tariladi, `transition` bilan) va fokusda `box-shadow: 0 0 0 3px` halqa chiqadigan tugma.

```solution html
<style>
  .panel { width: 320px; padding: 18px; background: white; border-radius: 14px; font-family: Arial;
           box-shadow: 0 1px 3px rgba(0, 0, 0, 0.08), 0 12px 32px rgba(0, 0, 0, 0.12); }
  .panel input { width: 100%; box-sizing: border-box; padding: 10px 12px; border: none; border-radius: 8px; background: #f1f5f9;
                 box-shadow: inset 0 2px 4px rgba(0, 0, 0, 0.12); font: inherit; margin-bottom: 12px; }
  .karta { padding: 10px 12px; margin-bottom: 8px; border-radius: 8px; background: white;
           box-shadow: 0 1px 3px rgba(0, 0, 0, 0.12); transition: box-shadow 0.2s, transform 0.2s; }
  .karta:hover { box-shadow: 0 8px 18px rgba(0, 0, 0, 0.15); transform: translateY(-3px); }
  .panel button { margin-top: 6px; padding: 10px 18px; border: none; border-radius: 8px; background: #7c3aed; color: white; font: inherit; }
  .panel button:focus-visible { outline: none; box-shadow: 0 0 0 3px #c4b5fd; }
</style>
<div class="panel">
  <input type="search" placeholder="Sozlamani qidirish" aria-label="Qidirish">
  <div class="karta">Bildirishnomalar</div>
  <div class="karta">Til va hudud</div>
  <div class="karta">Xavfsizlik</div>
  <button type="button">Saqlash</button>
</div>
```
