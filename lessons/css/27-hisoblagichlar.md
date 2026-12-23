---
title: CSS hisoblagichlar — avtomatik raqamlash
part: komponentlar
summary: counter-reset — hisoblagichni yaratish; counter-increment — oshirish; counter() — qiymatni content'da chiqarish; boshlang'ich qiymat va qadam; raqam uslubi (counter(nom, upper-roman)); ichma-ich hisoblagichlar (1.1, 1.2) va counters() funksiyasi
minutes: 20
w3s: css_counters css_counters_nested
---

CSS hisoblagichi — CSS ichidagi o'zgaruvchi son. U har safar ma'lum element uchraganda oshadi va uning qiymatini `::before` orqali sahifada chiqarish mumkin. Shu tarzda sarlavhalarni «1-bob», «2-bob» deb, bo'limlarni «1.1», «1.2» deb avtomatik raqamlash mumkin — HTML'da raqamni qo'lda yozish shart emas.

## Qoidalar

1. `counter-reset: nom;` — hisoblagichni yaratadi (va 0 ga tenglaydi). Odatda ota-elementga yoki `body` ga yoziladi.
2. `counter-increment: nom;` — har shu element uchraganda hisoblagichni 1 ga oshiradi.
3. `content: counter(nom);` — joriy qiymatni chiqaradi; faqat `::before` yoki `::after` ichida ishlaydi.
4. Boshlang'ich qiymat: `counter-reset: nom 4;` — birinchi oshirishdan keyin 5 bo'ladi. Qadam: `counter-increment: nom 2;` — 2 tadan oshadi.
5. Raqam uslubi: `counter(nom, upper-roman)`, `lower-alpha`, `decimal-leading-zero` va boshqalar (ro'yxat markerlari bilan bir xil).
6. Ichma-ich raqamlash (1.1, 1.2): har darajada alohida hisoblagich yoki bitta hisoblagich va `counters(nom, ".")` funksiyasi.
7. Raqamlash faqat ko'rinish uchun — ekran o'quvchi dasturlar va nusxa olish uni har doim ham ko'rmaydi. Haqiqiy tartibli ro'yxat kerak bo'lsa `<ol>` ishlating.

## Oddiy hisoblagich

```html
<style>
  .maqola { counter-reset: bob; font-family: Arial; }
  .maqola h3 { counter-increment: bob; }
  .maqola h3::before { content: counter(bob) "-bob. "; color: #2563eb; }
</style>
<div class="maqola">
  <h3>Kirish</h3>
  <p>Matn...</p>
  <h3>Asosiy qism</h3>
  <p>Matn...</p>
  <h3>Xulosa</h3>
  <p>Matn...</p>
</div>
```

* `counter-reset: bob` — `.maqola` boshida «bob» nomli hisoblagich 0 ga tenglandi;
* har `h3` uchraganda u 1 ga oshdi: 1, 2, 3;
* `::before` da `counter(bob)` qiymat, keyin `"-bob. "` matni chiqdi. Sarlavha qo'shilsa yoki o'chirilsa, raqamlar o'zi to'g'rilanadi.

## Boshlang'ich qiymat, qadam va uslub

```html
<style>
  .a { counter-reset: n 4; }
  .a p { counter-increment: n; }
  .a p::before { content: counter(n) ". "; font-weight: bold; }
  .b { counter-reset: juft; }
  .b p { counter-increment: juft 2; }
  .b p::before { content: counter(juft) " — "; color: #16a34a; }
  .c { counter-reset: qism; }
  .c p { counter-increment: qism; }
  .c p::before { content: counter(qism, upper-roman) " qism: "; color: #b91c1c; }
  .d { counter-reset: savol; }
  .d p { counter-increment: savol; }
  .d p::before { content: counter(savol, lower-alpha) ") "; }
</style>
<div class="a"><p>5 dan boshlandi</p><p>keyingisi</p></div>
<div class="b"><p>2 tadan</p><p>oshadi</p><p>juft sonlar</p></div>
<div class="c"><p>Rim raqamlari</p><p>bilan</p></div>
<div class="d"><p>harflar</p><p>bilan</p><p>variantlar</p></div>
```

* `counter-reset: n 4` — hisoblagich 4 dan boshlandi, birinchi paragrafda 5 bo'ldi;
* `counter-increment: juft 2` — 2, 4, 6;
* `counter(qism, upper-roman)` — I, II; `lower-alpha` — a, b, c.

## Ichma-ich hisoblagichlar

### Har daraja uchun alohida

```html
<style>
  .hujjat { counter-reset: bolim; font-family: Arial; }
  .hujjat h3 { counter-increment: bolim; counter-reset: band; margin-bottom: 4px; }
  .hujjat h3::before { content: counter(bolim) ". "; }
  .hujjat p { counter-increment: band; margin: 2px 0 2px 16px; }
  .hujjat p::before { content: counter(bolim) "." counter(band) " "; color: #64748b; }
</style>
<div class="hujjat">
  <h3>Umumiy qoidalar</h3>
  <p>Darsga kechikmaslik</p>
  <p>Telefonni o'chirish</p>
  <h3>Uy vazifalari</h3>
  <p>O'z vaqtida topshirish</p>
  <p>Toza yozish</p>
  <p>Manbani ko'rsatish</p>
</div>
```

* har `h3` bo'lim hisoblagichini oshiradi **va** band hisoblagichini qaytadan 0 qiladi (`counter-reset: band`);
* paragrafda ikkala hisoblagich birga: `counter(bolim) "." counter(band)` → 1.1, 1.2, keyin 2.1, 2.2, 2.3.

### counters() bilan ichma-ich ro'yxat

```html
<style>
  .daraxt ol { counter-reset: element; list-style: none; padding-left: 18px; }
  .daraxt li { counter-increment: element; }
  .daraxt li::before { content: counters(element, ".") " "; color: #7c3aed; font-weight: bold; }
</style>
<div class="daraxt">
  <ol>
    <li>HTML
      <ol><li>Teglar</li><li>Atributlar</li></ol>
    </li>
    <li>CSS
      <ol>
        <li>Selektorlar
          <ol><li>Oddiy</li><li>Kombinatorlar</li></ol>
        </li>
        <li>Ranglar</li>
      </ol>
    </li>
  </ol>
</div>
```

* har `ol` yangi «element» hisoblagichini yaratadi — ichma-ich `ol` larda bir nomli bir nechta hisoblagich paydo bo'ladi;
* `counters(element, ".")` — hamma darajadagi qiymatlarni nuqta bilan birlashtiradi: 2.1.2;
* chuqurlik qancha bo'lsa ham, qoida bitta.

## Nima qilish kerak

1. Uzun hujjat va qoidalar ro'yxatida bo'limlarni hisoblagich bilan raqamlang — qo'lda yozilgan raqamlar o'zgarishda chalkashadi.
2. `counter-reset` ni doim ota-elementga, `counter-increment` ni raqamlanadigan elementga yozing.
3. Ichma-ich raqamlashda har daraja sarlavhasida keyingi daraja hisoblagichini `counter-reset` qiling.
4. Daraxt ko'rinishidagi ro'yxatlar uchun `counters(nom, ".")` ishlating.

## O'zingizni tekshiring

```quiz
? Hisoblagichni yaratadigan xususiyat?
+ `counter-reset`
- `counter-increment`
- `counter-create`
- `counter()`

? Hisoblagich qiymati qayerda chiqariladi?
- Istalgan xususiyatda
+ `::before` yoki `::after` ning `content` ida
- Faqat `title` atributida
- `<ol>` ichida avtomatik

? `counter-reset: n 9;` va `counter-increment: n;` — birinchi element qanday raqam oladi?
- 9
+ 10
- 1
- 0

? Rim raqamlari bilan chiqarish uchun?
- `counter(n, roman)`
+ `counter(n, upper-roman)`
- `counter-style: roman`
- `counters(n, "I")`

? 1.2.3 ko'rinishidagi ichma-ich raqamlash uchun qaysi funksiya qulay?
- `counter()`
+ `counters()`
- `attr()`
- `calc()`
```

## Topshiriqlar

### 1. Qadamlar · Oson

Beshta paragrafni hisoblagich bilan «1-qadam:», «2-qadam:» ... deb raqamlang. Raqam qismi qalin va yashil bo'lsin.

```solution html
<style>
  .qadamlar { counter-reset: qadam; }
  .qadamlar p { counter-increment: qadam; }
  .qadamlar p::before { content: counter(qadam) "-qadam: "; font-weight: bold; color: #16a34a; }
</style>
<div class="qadamlar">
  <p>Kompyuterni yoqing</p>
  <p>Brauzerni oching</p>
  <p>Saytga kiring</p>
  <p>Darsni tanlang</p>
  <p>Mashqni bajaring</p>
</div>
```

### 2. Test variantlari · Oson

To'rtta variantni katta lotin harflari bilan raqamlang: «A)», «B)», «C)», «D)» (`upper-alpha`).

```solution html
<style>
  .variantlar { counter-reset: v; }
  .variantlar p { counter-increment: v; }
  .variantlar p::before { content: counter(v, upper-alpha) ") "; font-weight: bold; }
</style>
<div class="variantlar">
  <p>Toshkent</p>
  <p>Samarqand</p>
  <p>Buxoro</p>
  <p>Xiva</p>
</div>
```

### 3. Doira ichida raqam · O'rtacha

Uchta bosqichli jarayonni ko'rsating: har bosqich raqami 28×28px li ko'k doira ichida oq rangda chiqsin (`::before`, `display: inline-flex`, markazlangan), yonida bosqich matni.

```solution html
<style>
  .jarayon { counter-reset: b; font-family: Arial; }
  .jarayon p { counter-increment: b; display: flex; align-items: center; gap: 10px; }
  .jarayon p::before {
    content: counter(b);
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 28px;
    height: 28px;
    border-radius: 50%;
    background: #2563eb;
    color: white;
    font-weight: bold;
  }
</style>
<div class="jarayon">
  <p>Ro'yxatdan o'ting</p>
  <p>Kursni tanlang</p>
  <p>O'qishni boshlang</p>
</div>
```

### 4. Bo'lim va bandlar · O'rtacha

Ikki bo'limli qoidalar hujjati yozing: bo'lim sarlavhalari (`h3`) «1.», «2.», ularning ostidagi bandlar (`p`) «1.1», «1.2» ... deb raqamlansin, har yangi bo'limda bandlar qaytadan boshlansin.

```solution html
<style>
  .qoidalar { counter-reset: bolim; }
  .qoidalar h3 { counter-increment: bolim; counter-reset: band; }
  .qoidalar h3::before { content: counter(bolim) ". "; }
  .qoidalar p { counter-increment: band; margin-left: 16px; }
  .qoidalar p::before { content: counter(bolim) "." counter(band) " "; }
</style>
<div class="qoidalar">
  <h3>Sinfda</h3>
  <p>Ruxsat so'rab gapirish</p>
  <p>Partani toza saqlash</p>
  <h3>Tanaffusda</h3>
  <p>Yo'laklarda yugurmaslik</p>
  <p>Kattalarni hurmat qilish</p>
</div>
```

### 5. Kitob mundarijasi · Qiyin

Uch darajali mundarijani ichma-ich `ol` lar bilan yozing (kamida 2 bob, birida 2 daraja ichki bo'lim). Hamma raqamlar `counters()` bilan «1.», «1.1.», «1.1.1.» ko'rinishida chiqsin (oxirida nuqta), standart markerlar o'chirilgan, har daraja 20px ichkaridan boshlansin, birinchi daraja qalin.

```solution html
<style>
  .mundarija ol { counter-reset: m; list-style: none; padding-left: 20px; }
  .mundarija li { counter-increment: m; margin: 3px 0; }
  .mundarija li::before { content: counters(m, ".") ". "; color: #0f766e; }
  .mundarija > ol > li { font-weight: bold; }
  .mundarija > ol > li li { font-weight: normal; }
</style>
<nav class="mundarija">
  <ol>
    <li>HTML asoslari
      <ol>
        <li>Teglar
          <ol><li>Sarlavhalar</li><li>Paragraflar</li></ol>
        </li>
        <li>Atributlar</li>
      </ol>
    </li>
    <li>CSS asoslari
      <ol><li>Selektorlar</li><li>Ranglar</li></ol>
    </li>
  </ol>
</nav>
```
