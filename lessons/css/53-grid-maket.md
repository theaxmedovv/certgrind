---
title: 12 ustunli grid maket va @supports qoidasi
part: flex-grid
summary: 12 ustunli to'r g'oyasi (nega 12); repeat(12, 1fr) bilan to'r; elementga span bilan ustun berish (6+6, 4+4+4, 3+9, 8+4); ichma-ich grid; media query bilan ustunlarni o'zgartirish; @supports — brauzer xususiyatni qo'llashini tekshirish; not, and, or; selector() funksiyasi; zaxira uslub
minutes: 25
w3s: css_grid_12column css_supports_rule
---

Ko'plab saytlar va CSS freymvorklar (Bootstrap va boshqalar) sahifani **12 ta** teng ustunga bo'lingan to'r asosida quradi. Nega 12? Chunki 12 soni 2, 3, 4 va 6 ga qoldiqsiz bo'linadi: ikki teng qism (6+6), uch (4+4+4), to'rt (3+3+3+3), yon panel va kontent (3+9 yoki 4+8) — hammasi butun ustunlarda yoziladi. Grid bilan bunday to'rni bir necha qatorda yasash mumkin. Darsning ikkinchi qismida `@supports` — brauzer biror CSS imkoniyatini qo'llashini tekshirish qoidasi o'rganiladi.

## Qoidalar

1. 12 ustunli to'r: `display: grid; grid-template-columns: repeat(12, 1fr); gap: 16px;`.
2. Element nechta ustun egallashi `span` bilan beriladi: `.ustun-6 { grid-column: span 6; }` — yarim kenglik, `span 4` — uchdan bir, `span 3` — to'rtdan bir, `span 12` — to'liq.
3. Bir qatordagi `span` lar yig'indisi 12 ga teng bo'lsin: 6+6, 4+4+4, 3+9, 8+4. 12 dan oshsa, element keyingi qatorga o'tadi.
4. Telefonda hamma ustun to'liq kenglikda bo'lishi uchun mobile-first: avval `grid-column: span 12`, keyin `@media (min-width: ...)` ichida kichikroq span.
5. Grid ichma-ich bo'lishi mumkin: ustun ichida yana `display: grid`.
6. `@supports (xususiyat: qiymat) { ... }` — ichidagi qoidalar faqat brauzer shu xususiyat va qiymatni tushunsa qo'llanadi. `not`, `and`, `or` bilan birlashtirish mumkin.
7. `@supports selector(:has(a))` — selektor qo'llanishini tekshirish. Odatiy usul: avval hamma brauzerda ishlaydigan oddiy uslub, keyin `@supports` ichida zamonaviy uslub.

## 12 ustunli to'r

```html
<style>
  .tor { display: grid; grid-template-columns: repeat(12, 1fr); gap: 8px; margin-bottom: 8px; font: 12px Arial; }
  .tor div { padding: 10px 4px; background: #3b82f6; color: white; border-radius: 4px; text-align: center; }
  .s1 { grid-column: span 1; } .s3 { grid-column: span 3; } .s4 { grid-column: span 4; }
  .s6 { grid-column: span 6; } .s8 { grid-column: span 8; } .s9 { grid-column: span 9; } .s12 { grid-column: span 12; }
</style>
<div class="tor">
  <div class="s1">1</div><div class="s1">1</div><div class="s1">1</div><div class="s1">1</div><div class="s1">1</div><div class="s1">1</div>
  <div class="s1">1</div><div class="s1">1</div><div class="s1">1</div><div class="s1">1</div><div class="s1">1</div><div class="s1">1</div>
  <div class="s6">6</div><div class="s6">6</div>
  <div class="s4">4</div><div class="s4">4</div><div class="s4">4</div>
  <div class="s3">3</div><div class="s3">3</div><div class="s3">3</div><div class="s3">3</div>
  <div class="s3">3</div><div class="s9">9</div>
  <div class="s8">8</div><div class="s4">4</div>
  <div class="s12">12</div>
</div>
```

* birinchi qator — to'rning o'zi: 12 ta teng ustun;
* har qatorda span'lar yig'indisi 12: 6+6, 4+4+4, 3+3+3+3, 3+9, 8+4;
* class nomlari raqam bilan (`.s6`) — qaysi element qancha joy olishi HTML'ning o'zida ko'rinadi.

## Moslashuvchan 12 ustunli sahifa

Natija oynasini toraytirib-kengaytirib ko'ring:

```html
<style>
  * { box-sizing: border-box; }
  .sahifa { display: grid; grid-template-columns: repeat(12, 1fr); gap: 12px; font: 14px Arial; }
  .sahifa > * { grid-column: span 12; padding: 12px; border-radius: 8px; }
  header { background: #1e293b; color: white; }
  .yon { background: #fef3c7; }
  .asosiy { background: #e0f2fe; }
  .karta { background: #ede9fe; }
  footer { background: #e2e8f0; }
  @media (min-width: 560px) {
    .karta { grid-column: span 6; }
  }
  @media (min-width: 820px) {
    .yon { grid-column: span 3; }
    .asosiy { grid-column: span 9; }
    .karta { grid-column: span 4; }
  }
</style>
<div class="sahifa">
  <header>Sarlavha — doim 12</header>
  <aside class="yon">Yon panel: 12 → 3</aside>
  <main class="asosiy">Asosiy qism: 12 → 9</main>
  <div class="karta">Karta: 12 → 6 → 4</div>
  <div class="karta">Karta</div>
  <div class="karta">Karta</div>
  <footer>Pastki qism — doim 12</footer>
</div>
```

1. Telefon: hamma element `span 12` — ustma-ust;
2. 560px dan: kartalar `span 6` — ikkitadan qatorda (uchinchisi keyingi qatorda);
3. 820px dan: yon panel 3 + asosiy 9 ustun, kartalar `span 4` — uchtadan qatorda.

Faqat `grid-column` qiymati o'zgardi — to'rning o'zi (`repeat(12, 1fr)`) hamma ekranda bir xil.

### Ichma-ich grid

```html
<style>
  .tash { display: grid; grid-template-columns: repeat(12, 1fr); gap: 10px; font: 13px Arial; }
  .tash > div { padding: 10px; border-radius: 8px; background: #f1f5f9; }
  .chap { grid-column: span 8; }
  .ong { grid-column: span 4; }
  .ich { display: grid; grid-template-columns: repeat(2, 1fr); gap: 6px; margin-top: 8px; }
  .ich div { padding: 14px; background: #bbf7d0; border-radius: 6px; text-align: center; }
</style>
<div class="tash">
  <div class="chap">8 ustun — ichida o'z to'ri:
    <div class="ich"><div>A</div><div>B</div><div>C</div><div>D</div></div>
  </div>
  <div class="ong">4 ustun</div>
</div>
```

Tashqi to'r sahifani 8+4 ga bo'ldi, chap qism ichida esa yana bitta ikki ustunli to'r bor. Ichki to'r tashqisiga bog'liq emas.

## @supports

```html
<style>
  .test { padding: 10px; margin: 6px 0; border-radius: 6px; font: 14px Arial; background: #fee2e2; color: #991b1b; }
  .test::after { content: " — qo'llanmaydi"; }
  @supports (display: grid) {
    .t1 { background: #dcfce7; color: #166534; }
    .t1::after { content: " — qo'llanadi ✓"; }
  }
  @supports (backdrop-filter: blur(4px)) {
    .t2 { background: #dcfce7; color: #166534; }
    .t2::after { content: " — qo'llanadi ✓"; }
  }
  @supports selector(:has(p)) {
    .t3 { background: #dcfce7; color: #166534; }
    .t3::after { content: " — qo'llanadi ✓"; }
  }
  @supports (display: grid) and (gap: 10px) {
    .t4 { background: #dcfce7; color: #166534; }
    .t4::after { content: " — ikkalasi ham qo'llanadi ✓"; }
  }
  @supports not (display: kvadrat) {
    .t5 { background: #dcfce7; color: #166534; }
    .t5::after { content: " — 'kvadrat' degan qiymat yo'q, shuning uchun not rost ✓"; }
  }
</style>
<div class="test t1">display: grid</div>
<div class="test t2">backdrop-filter</div>
<div class="test t3">:has() selektori</div>
<div class="test t4">grid and gap</div>
<div class="test t5">not (display: kvadrat)</div>
```

* har blok odatda qizil («qo'llanmaydi»); brauzer shartni tushunsa, `@supports` ichidagi qoida uni yashilga bo'yaydi;
* `and` — ikkala shart ham rost bo'lsin; `or` — biri yetarli; `not` — teskari;
* `selector(...)` — selektorni tekshiradi (oddiy shart esa faqat xususiyat va qiymatni).

### Zaxira uslub bilan

```css
/* 1. Hamma brauzerda ishlaydigan oddiy uslub */
.kartalar { display: flex; flex-wrap: wrap; gap: 16px; }
.karta { width: 30%; }

/* 2. Grid'ni tushunadigan brauzerlar uchun yaxshiroq uslub */
@supports (display: grid) {
  .kartalar { display: grid; grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); }
  .karta { width: auto; }
}
```

Bugun deyarli hamma brauzer grid'ni qo'llaydi, shuning uchun `@supports` ko'proq yangi imkoniyatlar uchun ishlatiladi: `:has()`, `backdrop-filter`, `@container` kabi.

## Nima qilish kerak

1. Sahifa maketini 12 ustunli to'r asosida rejalashtiring: har bo'lim nechta ustun olishini yozib chiqing.
2. Mobile-first: hamma ustunlar avval `span 12`, kattaroq ekranlarda kichikroq span.
3. Bir qatordagi span'lar yig'indisi 12 ekanini tekshiring.
4. Yangi CSS imkoniyatini ishlatganda, avval oddiy zaxira uslub yozing, zamonaviyini esa `@supports` ichiga qo'ying.
5. Brauzer qo'llashini bilish uchun caniuse.com saytidan foydalaning.

## O'zingizni tekshiring

```quiz
? Nega to'r ko'pincha 12 ustunli qilinadi?
- 12 — omadli son
+ 12 soni 2, 3, 4 va 6 ga qoldiqsiz bo'linadi
- Brauzerlar faqat 12 ustunni qo'llaydi
- Ekranlar 12 dyuymli

? 12 ustunli to'rda element uchdan bir kenglikni egallashi uchun?
- `grid-column: span 3;`
+ `grid-column: span 4;`
- `grid-column: span 6;`
- `grid-column: 1 / 3;`

? Bir qatorda `span 8` va `span 6` li ikki element. Nima bo'ladi?
- Ikkalasi bir qatorda siqiladi
+ Yig'indi 12 dan oshgani uchun ikkinchi element keyingi qatorga o'tadi
- Ikkinchi element yashirinadi
- Xato beradi

? `@supports (display: grid) { ... }` ichidagi qoidalar qachon ishlaydi?
+ Brauzer `display: grid` ni tushunsa
- Sahifada grid konteyner bo'lsa
- Ekran keng bo'lsa
- Har doim

? Selektor qo'llanishini tekshirish uchun qaysi yozuv?
- `@supports (:has(p))`
+ `@supports selector(:has(p))`
- `@selector (:has(p))`
- `@supports has(p)`
```

## Topshiriqlar

### 1. 6+6 va 4+4+4 · Oson

12 ustunli to'r yasang va unda ikki qator ko'rsating: 6+6 va 4+4+4. Oraliq 10px.

```solution html
<style>
  .tor { display: grid; grid-template-columns: repeat(12, 1fr); gap: 10px; }
  .tor div { padding: 14px; background: #c7d2fe; border-radius: 6px; text-align: center; font-family: Arial; }
  .s6 { grid-column: span 6; }
  .s4 { grid-column: span 4; }
</style>
<div class="tor">
  <div class="s6">6</div><div class="s6">6</div>
  <div class="s4">4</div><div class="s4">4</div><div class="s4">4</div>
</div>
```

### 2. Yon panel 3 + kontent 9 · Oson

12 ustunli to'rda yon panel 3 ustun, asosiy kontent 9 ustun egallasin.

```solution html
<style>
  .tor { display: grid; grid-template-columns: repeat(12, 1fr); gap: 12px; font-family: Arial; }
  .tor > * { padding: 12px; border-radius: 8px; }
  aside { grid-column: span 3; background: #fef3c7; }
  main { grid-column: span 9; background: #e0f2fe; }
</style>
<div class="tor">
  <aside>Menyu</aside>
  <main>Asosiy kontent</main>
</div>
```

### 3. Moslashuvchan kartalar · O'rtacha

12 ustunli to'rda oltita karta: telefonda `span 12`, 520px dan `span 6`, 800px dan `span 4`, 1100px dan `span 2`. Faqat `min-width` ishlating.

```solution html
<style>
  .tor { display: grid; grid-template-columns: repeat(12, 1fr); gap: 10px; }
  .karta { grid-column: span 12; padding: 18px; background: #dcfce7; border-radius: 8px; font-family: Arial; }
  @media (min-width: 520px) { .karta { grid-column: span 6; } }
  @media (min-width: 800px) { .karta { grid-column: span 4; } }
  @media (min-width: 1100px) { .karta { grid-column: span 2; } }
</style>
<div class="tor">
  <div class="karta">1</div><div class="karta">2</div><div class="karta">3</div>
  <div class="karta">4</div><div class="karta">5</div><div class="karta">6</div>
</div>
```

### 4. @supports bilan shisha effekti · O'rtacha

Karta uslubini ikki bosqichda yozing: oddiy holatda deyarli shaffof bo'lmagan oq fon (`rgba(255, 255, 255, 0.9)`); `@supports (backdrop-filter: blur(8px))` ichida esa yarim shaffof fon (`rgba(255, 255, 255, 0.25)`) va `backdrop-filter: blur(8px)`. Karta rangli gradient fon ustida tursin.

```solution html
<style>
  .fon { padding: 30px; background: linear-gradient(135deg, #f97316, #7c3aed); border-radius: 12px; }
  .karta { padding: 16px; border-radius: 12px; background: rgba(255, 255, 255, 0.9); font-family: Arial; }
  @supports (backdrop-filter: blur(8px)) {
    .karta { background: rgba(255, 255, 255, 0.25); backdrop-filter: blur(8px); color: white; }
  }
</style>
<div class="fon">
  <div class="karta">Brauzer qo'llasa — shisha karta, aks holda oddiy oq karta.</div>
</div>
```

### 5. To'liq 12 ustunli sahifa · Qiyin

12 ustunli to'r asosida mobile-first sahifa yasang: `header` (12), `nav` (telefonda 12, 900px dan 2), `main` (telefonda 12, 900px dan 7), `aside` (telefonda 12, 900px dan 3), `footer` (12). `main` ichida ichma-ich to'r: to'rtta karta, telefonda 1 ustun, 600px dan 2 ustun (`repeat(2, 1fr)`). Yuqori qismga `@supports not (display: grid)` bilan oddiy zaxira (`display: block`) ham yozing.

```solution html
<style>
  * { box-sizing: border-box; }
  body { margin: 0; font-family: Arial; }
  .sahifa { display: grid; grid-template-columns: repeat(12, 1fr); gap: 12px; padding: 12px; }
  .sahifa > * { grid-column: span 12; padding: 12px; border-radius: 8px; }
  header { background: #1e293b; color: white; }
  nav { background: #f1f5f9; }
  main { background: #f8fafc; border: 1px solid #e2e8f0; }
  aside { background: #fef3c7; }
  footer { background: #e2e8f0; text-align: center; }
  .kartalar { display: grid; grid-template-columns: 1fr; gap: 10px; }
  .karta { padding: 14px; background: #e0e7ff; border-radius: 6px; }
  @media (min-width: 600px) { .kartalar { grid-template-columns: repeat(2, 1fr); } }
  @media (min-width: 900px) {
    nav { grid-column: span 2; }
    main { grid-column: span 7; }
    aside { grid-column: span 3; }
  }
  @supports not (display: grid) {
    .sahifa, .kartalar { display: block; }
  }
</style>
<div class="sahifa">
  <header>Bilimdon</header>
  <nav>Menyu</nav>
  <main>
    <h2>Kurslar</h2>
    <div class="kartalar">
      <div class="karta">HTML</div><div class="karta">CSS</div><div class="karta">Python</div><div class="karta">PCEP</div>
    </div>
  </main>
  <aside>Yangiliklar</aside>
  <footer>© 2026</footer>
</div>
```
