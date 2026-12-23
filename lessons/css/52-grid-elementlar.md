---
title: Grid elementlar — joylashtirish, nomli hududlar, tekislash va tartib
part: flex-grid
summary: Grid chiziqlari va raqamlari; grid-column va grid-row (start / end); span kalit so'zi; manfiy raqamlar (-1 — oxirgi chiziq); grid-area qisqa yozuvi; grid-template-areas va nomli hududlar; justify-self, align-self, place-self; order va grid-auto-flow: dense; elementlarni ustma-ust qo'yish
minutes: 30
w3s: css_grid_item css_grid_item_name css_grid_item_align css_grid_item_order
---

51-darsda grid elementlar to'rga o'zi, tartib bilan joylashardi: chapdan o'ngga, keyin keyingi qatorga. Endi har bir elementga aniq joy beramiz: qaysi ustundan qaysi ustungacha, qaysi qatordan qaysi qatorgacha egallasin. Shuningdek, hududlarga nom berib, maketni «rasm chizgandek» yozish usuli o'rganiladi.

## Qoidalar

1. To'r **chiziqlardan** iborat: 3 ta ustunli to'rda 4 ta vertikal chiziq bor (1, 2, 3, 4). Chiziqlar 1 dan boshlab sanaladi, oxiridan esa manfiy: `-1` — oxirgi chiziq.
2. `grid-column: 1 / 3;` — element 1-chiziqdan 3-chiziqgacha, ya'ni **ikki** ustunni egallaydi. `grid-row: 2 / 4;` — xuddi shunday qatorlar uchun.
3. `span`: `grid-column: span 2;` — joriy joyidan boshlab 2 ta ustun; `grid-column: 2 / span 3;` — 2-chiziqdan 3 ta ustun.
4. `grid-column: 1 / -1;` — butun kenglik (birinchi chiziqdan oxirgisigacha).
5. `grid-area: qator-boshi / ustun-boshi / qator-oxiri / ustun-oxiri;` — to'rttasi bitta qatorda. Yoki `grid-area: nom;` — nomli hudud.
6. `grid-template-areas` — konteynerda maketni so'zlar bilan chizish: har qator qo'shtirnoq ichida, har so'z bitta hujayra, `.` — bo'sh hujayra. Elementlarga esa `grid-area: header;` kabi nom beriladi.
7. Bitta elementni hujayra ichida tekislash: `justify-self`, `align-self`, `place-self`. Tartib: `order` (flex'dagi kabi); `grid-auto-flow: dense;` — bo'sh qolgan teshiklarni keyingi kichik elementlar bilan to'ldiradi.

## Chiziqlar va span

```html
<style>
  .g { display: grid; grid-template-columns: repeat(4, 1fr); grid-auto-rows: 50px; gap: 6px; font: 12px Arial; }
  .g div { padding: 6px; background: #93c5fd; border-radius: 6px; }
  .g .a { grid-column: 1 / 3; background: #3b82f6; color: white; }
  .g .b { grid-column: span 2; grid-row: span 2; background: #16a34a; color: white; }
  .g .c { grid-column: 1 / -1; background: #f97316; color: white; }
</style>
<div class="g">
  <div class="a">grid-column: 1 / 3</div>
  <div class="b">span 2 × span 2</div>
  <div>3</div><div>4</div>
  <div class="c">grid-column: 1 / -1 — butun qator</div>
  <div>6</div><div>7</div><div>8</div><div>9</div>
</div>
```

* ko'k element 1- va 3-chiziq orasida — ikki ustun;
* yashil — ikki ustun va ikki qator (2×2 kvadrat);
* 3- va 4-elementlar bo'sh qolgan joylarga tushdi;
* to'q sariq element `1 / -1` bilan to'liq qatorni egalladi — ustunlar soni o'zgarsa ham doim to'liq kenglikda bo'ladi.

## Nomli hududlar

```html
<style>
  .sayt { display: grid; gap: 8px; height: 280px; font: 14px Arial;
          grid-template-columns: 160px 1fr 1fr;
          grid-template-rows: 50px 1fr 40px;
          grid-template-areas:
            "header header header"
            "yon    asosiy asosiy"
            "footer footer footer"; }
  .sayt > * { padding: 10px; border-radius: 8px; color: white; }
  .s-header { grid-area: header; background: #1e293b; }
  .s-yon { grid-area: yon; background: #0f766e; }
  .s-asosiy { grid-area: asosiy; background: #2563eb; }
  .s-footer { grid-area: footer; background: #475569; }
  @media (max-width: 520px) {
    .sayt { height: auto; grid-template-columns: 1fr; grid-template-rows: auto;
            grid-template-areas: "header" "asosiy" "yon" "footer"; }
  }
</style>
<div class="sayt">
  <header class="s-header">header</header>
  <aside class="s-yon">yon</aside>
  <main class="s-asosiy">asosiy</main>
  <footer class="s-footer">footer</footer>
</div>
```

* `grid-template-areas` — maket so'zlar bilan «chizilgan»: har qo'shtirnoq bir qator, har so'z bir ustun;
* bir xil nom yonma-yon takrorlansa (`header header header`), element o'sha hujayralarni birlashtirib egallaydi;
* elementlarga faqat `grid-area: nom;` yoziladi — chiziq raqamlari kerak emas;
* tor ekranda faqat `grid-template-areas` o'zgartirildi: hamma hududlar bitta ustunda, `asosiy` yon paneldan oldin. Hudud to'rtburchak bo'lishi kerak — «L» shaklidagi hudud ishlamaydi.

## Tekislash: justify-self, align-self

```html
<style>
  .t { display: grid; grid-template-columns: repeat(4, 1fr); grid-auto-rows: 80px; gap: 6px; background: #f1f5f9; padding: 6px; font: 11px Arial; }
  .t div { padding: 6px 8px; background: #a855f7; color: white; border-radius: 4px; }
</style>
<div class="t">
  <div>stretch (standart)</div>
  <div style="justify-self: start; align-self: start;">start</div>
  <div style="place-self: center;">place-self: center</div>
  <div style="justify-self: end; align-self: end;">end</div>
</div>
```

`place-self: center` = `align-self: center; justify-self: center;`. Bu xususiyatlar konteynerdagi `justify-items`/`align-items` ni faqat shu element uchun almashtiradi.

## Tartib, dense va ustma-ust qo'yish

```html
<style>
  .d { display: grid; grid-template-columns: repeat(4, 1fr); grid-auto-rows: 44px; gap: 6px; margin-bottom: 10px; font: 12px Arial; }
  .d div { display: grid; place-items: center; background: #fb923c; color: white; border-radius: 6px; }
  .d .keng { grid-column: span 3; background: #c2410c; }
  .zich { grid-auto-flow: dense; }
  .u { display: grid; width: 240px; font-family: Arial; }
  .u > * { grid-area: 1 / 1; }
  .u img { width: 100%; border-radius: 10px; }
  .u p { align-self: end; margin: 0; padding: 10px; color: white; background: linear-gradient(transparent, rgba(0, 0, 0, 0.7)); border-radius: 0 0 10px 10px; }
</style>
<div class="d"><div>1</div><div class="keng">2 (span 3)</div><div>3</div><div class="keng">4 (span 3)</div><div>5</div><div style="order: -1;">6 (order -1)</div></div>
<div class="d zich"><div>1</div><div class="keng">2 (span 3)</div><div>3</div><div class="keng">4 (span 3)</div><div>5</div><div style="order: -1;">6 (order -1)</div></div>
<div class="u">
  <img src="/static/img/frontend/manzara.svg" alt="Tog' manzarasi">
  <p>Rasm ustidagi matn — grid bilan</p>
</div>
```

* birinchi to'rda keng elementlar sig'magani uchun keyingi qatorga o'tdi va orqasida teshiklar qoldi; `order: -1` li 6-element birinchi bo'ldi;
* ikkinchi to'rda `grid-auto-flow: dense` — keyingi kichik elementlar orqaga qaytib, teshiklarni to'ldirdi;
* oxirgi blok: rasm va matnga bir xil `grid-area: 1 / 1` — ikkalasi bitta hujayrada ustma-ust turibdi, `position: absolute` kerak bo'lmadi.

## Nima qilish kerak

1. Sahifa maketini `grid-template-areas` bilan yozing — kodning o'zi maketning rasmi bo'ladi.
2. Moslashish uchun media query ichida faqat `grid-template-areas` va `grid-template-columns` ni o'zgartiring.
3. To'liq kenglikdagi element uchun `grid-column: 1 / -1` ishlating.
4. Galereyada katta rasmlarni `span 2` bilan ajrating va teshiklar qolsa `grid-auto-flow: dense` qo'shing.
5. Ustma-ust qo'yish kerak bo'lganda `position: absolute` o'rniga bir xil `grid-area` ni sinab ko'ring.

## O'zingizni tekshiring

```quiz
? `grid-column: 2 / 4;` element nechta ustunni egallaydi?
- 4
- 3
+ 2
- 1

? `grid-column: 1 / -1;` nima?
+ Element birinchi chiziqdan oxirgi chiziqgacha — butun kenglikni egallaydi
- Element oxirgi ustunda
- Element ko'rinmaydi
- Xato yozuv

? `grid-row: span 3;` nimani bildiradi?
- 3-qatorda turadi
+ Joriy joyidan boshlab 3 ta qatorni egallaydi
- 3 px balandlikda
- 3-chiziqgacha

? `grid-template-areas` da `.` belgisi nima?
- Xato
+ Bo'sh hujayra
- Hamma hujayralar
- Nuqtali chiziq

? Elementni o'z hujayrasida gorizontal va vertikal markazlash uchun?
- `place-items: center;` elementning o'ziga
+ `place-self: center;`
- `margin: center;`
- `grid-area: center;`

? To'rdagi bo'sh teshiklarni keyingi elementlar bilan to'ldirish uchun?
- `order: 0;`
+ `grid-auto-flow: dense;`
- `grid-gap: 0;`
- `fill: auto;`
```

## Topshiriqlar

### 1. Keng sarlavha · Oson

3 ustunli to'rda birinchi element (sarlavha) butun qatorni egallasin (`grid-column: 1 / -1`), qolgan oltita element oddiy joylashsin.

```solution html
<style>
  .grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; font-family: Arial; }
  .grid div { padding: 14px; background: #e0f2fe; border-radius: 6px; }
  .grid .sarlavha { grid-column: 1 / -1; background: #0369a1; color: white; }
</style>
<div class="grid">
  <div class="sarlavha">Kurslar</div>
  <div>1</div><div>2</div><div>3</div><div>4</div><div>5</div><div>6</div>
</div>
```

### 2. Katta karta · Oson

4 ustunli to'rda (qatorlar 70px) birinchi karta 2×2 joyni egallasin (`grid-column: span 2; grid-row: span 2`), qolganlari bittadan.

```solution html
<style>
  .grid { display: grid; grid-template-columns: repeat(4, 1fr); grid-auto-rows: 70px; gap: 8px; }
  .grid div { background: #fde68a; border-radius: 8px; }
  .grid .katta { grid-column: span 2; grid-row: span 2; background: #f59e0b; }
</style>
<div class="grid">
  <div class="katta"></div><div></div><div></div><div></div><div></div><div></div><div></div><div></div><div></div>
</div>
```

### 3. Nomli maket · O'rtacha

`grid-template-areas` bilan maket yasang: tepada `header` (to'liq), o'rtada `menyu`, `asosiy`, `reklama` (180px 1fr 140px), pastda `footer` (to'liq). Har bir hududga rang bering.

```solution html
<style>
  .maket { display: grid; gap: 8px; min-height: 260px; font-family: Arial;
           grid-template-columns: 180px 1fr 140px;
           grid-template-rows: 50px 1fr 40px;
           grid-template-areas: "header header header" "menyu asosiy reklama" "footer footer footer"; }
  .maket > * { padding: 10px; border-radius: 6px; }
  header { grid-area: header; background: #c7d2fe; }
  nav { grid-area: menyu; background: #bbf7d0; }
  main { grid-area: asosiy; background: #e0f2fe; }
  aside { grid-area: reklama; background: #fbcfe8; }
  footer { grid-area: footer; background: #e2e8f0; }
</style>
<div class="maket">
  <header>Sarlavha</header>
  <nav>Menyu</nav>
  <main>Asosiy kontent</main>
  <aside>Reklama</aside>
  <footer>Pastki qism</footer>
</div>
```

### 4. Moslashuvchan nomli maket · O'rtacha

3-topshiriqdagi maketni 600px dan tor oynada bitta ustunga o'tkazing: tartib `header`, `asosiy`, `menyu`, `reklama`, `footer`. Media query ichida faqat `grid-template-columns`, `grid-template-rows` va `grid-template-areas` ni o'zgartiring.

```solution html
<style>
  .maket { display: grid; gap: 8px; font-family: Arial;
           grid-template-columns: 180px 1fr 140px;
           grid-template-rows: 50px 160px 40px;
           grid-template-areas: "header header header" "menyu asosiy reklama" "footer footer footer"; }
  .maket > * { padding: 10px; border-radius: 6px; }
  header { grid-area: header; background: #c7d2fe; }
  nav { grid-area: menyu; background: #bbf7d0; }
  main { grid-area: asosiy; background: #e0f2fe; }
  aside { grid-area: reklama; background: #fbcfe8; }
  footer { grid-area: footer; background: #e2e8f0; }
  @media (max-width: 600px) {
    .maket { grid-template-columns: 1fr; grid-template-rows: auto;
             grid-template-areas: "header" "asosiy" "menyu" "reklama" "footer"; }
  }
</style>
<div class="maket">
  <header>Sarlavha</header>
  <nav>Menyu</nav>
  <main>Asosiy kontent</main>
  <aside>Reklama</aside>
  <footer>Pastki qism</footer>
</div>
```

### 5. Mozaika galereya · Qiyin

Mozaika galereya yasang: `repeat(auto-fill, minmax(110px, 1fr))` ustunlar, `grid-auto-rows: 110px`, oraliq 8px, `grid-auto-flow: dense`. O'nta rasm: ba'zilari `.keng` (`grid-column: span 2`), ba'zilari `.baland` (`grid-row: span 2`), bittasi `.katta` (2×2). Rasmlar `width: 100%; height: 100%; object-fit: cover`. Har kartada rasm ustida pastki chapda kichik yozuv — rasm va yozuvga bir xil `grid-area: 1 / 1` berib ustma-ust qo'ying.

```solution html
<style>
  .mozaika { display: grid; grid-template-columns: repeat(auto-fill, minmax(110px, 1fr)); grid-auto-rows: 110px; gap: 8px; grid-auto-flow: dense; font: 12px Arial; }
  .m { display: grid; border-radius: 8px; overflow: hidden; }
  .m > * { grid-area: 1 / 1; }
  .m img { width: 100%; height: 100%; object-fit: cover; }
  .m span { align-self: end; justify-self: start; margin: 6px; padding: 2px 8px; border-radius: 999px; background: rgba(0, 0, 0, 0.6); color: white; }
  .keng { grid-column: span 2; }
  .baland { grid-row: span 2; }
  .katta { grid-column: span 2; grid-row: span 2; }
</style>
<div class="mozaika">
  <div class="m katta"><img src="/static/img/frontend/manzara.svg" alt="Tog'"><span>Tog'</span></div>
  <div class="m"><img src="/static/img/frontend/olma.svg" alt="Olma"><span>Olma</span></div>
  <div class="m baland"><img src="/static/img/frontend/mushuk.svg" alt="Mushuk"><span>Mushuk</span></div>
  <div class="m keng"><img src="/static/img/frontend/manzara.svg" alt="Vodiy"><span>Vodiy</span></div>
  <div class="m"><img src="/static/img/frontend/avatar.svg" alt="Avatar"><span>Profil</span></div>
  <div class="m"><img src="/static/img/frontend/olma.svg" alt="Bog'"><span>Bog'</span></div>
  <div class="m keng"><img src="/static/img/frontend/manzara.svg" alt="Ko'l"><span>Ko'l</span></div>
  <div class="m baland"><img src="/static/img/frontend/mushuk.svg" alt="Uy hayvoni"><span>Uy hayvoni</span></div>
  <div class="m"><img src="/static/img/frontend/olma.svg" alt="Hosil"><span>Hosil</span></div>
  <div class="m"><img src="/static/img/frontend/avatar.svg" alt="O'quvchi"><span>O'quvchi</span></div>
</div>
```
