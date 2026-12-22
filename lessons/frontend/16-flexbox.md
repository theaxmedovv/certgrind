---
title: Flexbox
part: css-joylashuv
summary: display flex, asosiy va ko'ndalang o'q, justify-content, align-items, gap, flex-wrap, flex-direction, flex-grow va flex
minutes: 35
---

Elementlarni bir qatorga terish, ularni markazga qo'yish, oralarini teng taqsimlash — bularni eski usullar bilan qilish juda qiyin edi. **Flexbox** (moslashuvchan quti) shu muammolarni bir necha qator CSS bilan hal qiladi. Bugungi saytlardagi menyu, tugmalar qatori, kartochkalar va «sarlavha — tugma» juftliklarining deyarli hammasi flexbox bilan qilingan.

## Qoidalar

1. Flexbox **ota-onaga** yoqiladi: `display: flex`. Shunda uning **bevosita** bolalari flex-elementlarga aylanadi va bir qatorga tiziladi.
2. Asosiy o'q (`main axis`) — elementlar tiziladigan yo'nalish; standart holatda gorizontal. Ko'ndalang o'q (`cross axis`) unga perpendikulyar.
3. `justify-content` elementlarni **asosiy o'q** bo'ylab, `align-items` esa **ko'ndalang o'q** bo'ylab joylaydi.
4. `flex-direction: column` o'qlarni almashtiradi: endi `justify-content` vertikal, `align-items` gorizontal ishlaydi.
5. Elementlar orasidagi masofa uchun `margin` emas, `gap` ishlating.
6. Standart holatda elementlar bitta qatorga siqiladi; yangi qatorga o'tishi uchun `flex-wrap: wrap` kerak.
7. `flex: 1` elementga bo'sh joyni egallashni buyuradi; bir nechta elementda bo'lsa, joy teng bo'linadi.
8. Flexbox **bir o'lchamli** joylashuv uchun: qator yoki ustun. Ham qator, ham ustun kerak bo'lsa — keyingi darsdagi Grid.

## display: flex

```html
<style>
  .qator { display: flex; gap: 10px; padding: 10px; background-color: #f1f5f9; border-radius: 8px; }
  .qator div { padding: 12px 18px; background-color: #6366f1; color: white; border-radius: 6px; font-family: Arial, sans-serif; }
</style>
<div class="qator">
  <div>1</div>
  <div>2</div>
  <div>3</div>
</div>
```

`display: flex` ni o'chirib ko'ring — bloklar yana bir-birining ostiga tushadi. `gap` qiymatini o'zgartiring.

## justify-content: asosiy o'q bo'ylab

| Qiymat | Natija |
|---|---|
| `flex-start` | Boshiga (standart) |
| `center` | Markazga |
| `flex-end` | Oxiriga |
| `space-between` | Birinchisi boshida, oxirgisi oxirida, qolgan joy oralarga |
| `space-around` | Har bir element atrofida teng joy |
| `space-evenly` | Barcha oraliqlar teng |

```html
<style>
  .q { display: flex; margin-bottom: 8px; padding: 6px; background-color: #f1f5f9; border-radius: 6px; font: 13px Arial, sans-serif; }
  .q span { padding: 6px 12px; background-color: #0ea5e9; color: white; border-radius: 4px; }
  .a { justify-content: center; }
  .b { justify-content: flex-end; }
  .c { justify-content: space-between; }
  .d { justify-content: space-evenly; }
</style>
<div class="q a"><span>A</span><span>B</span><span>C</span></div>
<div class="q b"><span>A</span><span>B</span><span>C</span></div>
<div class="q c"><span>A</span><span>B</span><span>C</span></div>
<div class="q d"><span>A</span><span>B</span><span>C</span></div>
```

Tartib: `center`, `flex-end`, `space-between`, `space-evenly`.

## align-items: ko'ndalang o'q bo'ylab

```html
<style>
  .q { display: flex; gap: 8px; height: 90px; margin-bottom: 8px; padding: 6px; background-color: #fef3c7; border-radius: 6px; }
  .q div { padding: 6px 12px; background-color: #f59e0b; color: white; border-radius: 4px; font-family: Arial, sans-serif; }
  .q .baland { padding: 18px 12px; }
  .start { align-items: flex-start; }
  .mark { align-items: center; }
  .chuz { align-items: stretch; }
</style>
<div class="q start"><div>flex-start</div><div class="baland">baland</div></div>
<div class="q mark"><div>center</div><div class="baland">baland</div></div>
<div class="q chuz"><div>stretch (standart)</div><div class="baland">baland</div></div>
```

### Mashhur hiyla: aniq markazga qo'yish

Ikki qator CSS bilan istalgan narsani qutining **qoq o'rtasiga** qo'yish mumkin:

```html
<style>
  .sahna { display: flex; justify-content: center; align-items: center; height: 160px; background-color: #ecfeff; border: 2px dashed #06b6d4; border-radius: 10px; }
  .sahna p { margin: 0; padding: 12px 20px; background-color: white; border-radius: 8px; font-family: Arial, sans-serif; }
</style>
<div class="sahna">
  <p>Men qoq o'rtadaman 🎯</p>
</div>
```

## flex-direction va flex-wrap

```html
<style>
  .ustun { display: flex; flex-direction: column; gap: 6px; width: 200px; margin-bottom: 14px; }
  .ustun a { padding: 8px 12px; background-color: #e0e7ff; color: #3730a3; text-decoration: none; border-radius: 6px; font-family: Arial, sans-serif; }
  .teg { display: flex; flex-wrap: wrap; gap: 6px; width: 260px; }
  .teg span { padding: 4px 10px; background-color: #dcfce7; color: #166534; border-radius: 999px; font: 14px Arial, sans-serif; }
</style>
<nav class="ustun">
  <a href="#">Profil</a>
  <a href="#">Sozlamalar</a>
  <a href="#">Chiqish</a>
</nav>
<div class="teg">
  <span>HTML</span><span>CSS</span><span>Flexbox</span><span>Grid</span><span>JavaScript</span><span>Dizayn</span><span>Git</span>
</div>
```

`flex-wrap: wrap` ni olib tashlang — teglar bitta qatorga siqilib, quti chegarasidan chiqib ketadi.

## flex-grow va flex: bo'sh joyni egallash

Bolalarga ham xususiyat berish mumkin. Eng ko'p ishlatiladigani — `flex: 1`:

```html
<style>
  .qidiruv { display: flex; gap: 8px; margin-bottom: 14px; }
  .qidiruv input { flex: 1; padding: 8px; border: 2px solid #cbd5e1; border-radius: 6px; }
  .qidiruv button { padding: 8px 16px; border: 0; background-color: #2563eb; color: white; border-radius: 6px; }
  .ustunlar { display: flex; gap: 8px; font-family: Arial, sans-serif; }
  .ustunlar div { padding: 10px; background-color: #fce7f3; border-radius: 6px; }
  .bir { flex: 1; }
  .ikki { flex: 2; }
</style>
<form class="qidiruv">
  <input type="search" placeholder="Qidirish..." aria-label="Qidirish">
  <button>Topish</button>
</form>
<div class="ustunlar">
  <div class="bir">flex: 1</div>
  <div class="ikki">flex: 2 — ikki barobar keng</div>
  <div class="bir">flex: 1</div>
</div>
```

Qidiruv maydoni tugmadan qolgan **hamma** joyni oldi. Elementning o'lchami kichrayib ketmasligi uchun esa `flex-shrink: 0` yoziladi.

## Amaliy misol: sayt sarlavhasi

Logotip chapda, menyu o'ngda — bu flexbox'ning eng ko'p uchraydigan ishi:

```html
<style>
  header { display: flex; justify-content: space-between; align-items: center; padding: 12px 20px; background-color: #0f172a; color: white; font-family: Arial, sans-serif; border-radius: 10px; }
  .logo { font-weight: 800; font-size: 20px; }
  header nav { display: flex; gap: 16px; }
  header a { color: #cbd5e1; text-decoration: none; }
  header a:hover { color: white; }
</style>
<header>
  <div class="logo">🌐 Sayt</div>
  <nav>
    <a href="#">Bosh sahifa</a>
    <a href="#">Blog</a>
    <a href="#">Aloqa</a>
  </nav>
</header>
```

!!! tip "O'yin orqali mashq"
    [flexboxfroggy.com](https://flexboxfroggy.com/) — qurbaqalarni flexbox bilan nilufar bargiga yetkazadigan o'yin. Barcha bosqichlarni o'ting — xususiyatlar o'zi yodda qoladi.

## Nima qilish kerak

1. Sahifangizdagi `header` ga `display: flex`, `justify-content: space-between` va `align-items: center` bering.
2. Menyu (`nav`) ni ham flex qiling va havolalar orasini `gap` bilan bering.
3. Kartochkalarni o'rab turgan blokka `display: flex`, `flex-wrap: wrap` va `gap` qo'shing.
4. Kartochkalarga `flex: 1` va `min-width: 200px` bering — oyna torayganda ular yangi qatorga o'tadi.
5. Bitta element (masalan, «Kirish» tugmasi) ni qutining qoq o'rtasiga qo'ying.
6. Flexbox Froggy o'yinini oxirigacha o'ting.

## O'zingizni tekshiring

```quiz
? Flexbox qaysi elementga yoqiladi?
+ Ota-onaga (konteynerga) — `display: flex`
- Har bir bolaga alohida
- Faqat `<body>` ga
- `<html>` ga

? Standart holatda flex-elementlar qanday tiziladi?
+ Gorizontal, bitta qatorga
- Vertikal, ustun bo'lib
- Tasodifiy
- Har biri yangi qatordan

? Elementlarni gorizontal markazga qo'yish uchun (`flex-direction: row`) nima yoziladi?
- `align-items: center;`
+ `justify-content: center;`
- `text-align: middle;`
- `flex: center;`

? `justify-content: space-between` nima qiladi?
- Hamma elementni markazga yig'adi
+ Birinchi elementni boshiga, oxirgisini oxiriga qo'yib, qolgan joyni oralarga bo'ladi
- Elementlarni teskari tartibda chiqaradi
- Elementlar orasini olib tashlaydi

? Elementlar sig'masa yangi qatorga o'tishi uchun nima kerak?
- `flex-direction: column;`
+ `flex-wrap: wrap;`
- `overflow: auto;`
- `display: block;`

? `flex-direction: column` bo'lganda `justify-content` qaysi yo'nalishda ishlaydi?
- Gorizontal
+ Vertikal
- Umuman ishlamaydi
- Diagonal
> Asosiy o'q ustun bo'ylab, ya'ni vertikal bo'lib qoladi.
```

## Topshiriqlar

### 1. Tugmalar qatori · Oson

Uchta tugmani bir qatorga, oralarini 12px qilib tering va qator ichida o'ng tomonga suring.

```html
<div class="tugmalar">
  <button>Bekor qilish</button>
  <button>Qoralama</button>
  <button>Saqlash</button>
</div>
```

```solution html
<style>
  .tugmalar {
    display: flex;
    gap: 12px;
    justify-content: flex-end;
  }
</style>
<div class="tugmalar">
  <button>Bekor qilish</button>
  <button>Qoralama</button>
  <button>Saqlash</button>
</div>
```

### 2. Qoq o'rtada · Oson

Balandligi 200px bo'lgan qutining qoq o'rtasiga «Yuklanmoqda...» yozuvini flexbox bilan joylashtiring.

```html
<div class="oyna">
  <p>Yuklanmoqda...</p>
</div>
```

```solution html
<style>
  .oyna {
    display: flex;
    justify-content: center;
    align-items: center;
    height: 200px;
    background-color: #f1f5f9;
    border-radius: 10px;
  }
</style>
<div class="oyna">
  <p>Yuklanmoqda...</p>
</div>
```

### 3. Sayt sarlavhasi · O'rtacha

Sarlavha yasang: chapda logotip, o'rtada menyu (havolalar orasida 20px), o'ngda «Kirish» tugmasi. Hammasi vertikal bo'yicha markazda, sarlavha qorong'i fonda.

```html
<header>
  <div class="logo">Bilimdon</div>
  <nav>
    <a href="#">Darslar</a>
    <a href="#">Testlar</a>
    <a href="#">Reyting</a>
  </nav>
  <button>Kirish</button>
</header>
```

```solution html
<style>
  header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 12px 20px;
    background-color: #1e293b;
    font-family: Arial, sans-serif;
  }
  .logo {
    color: white;
    font-weight: bold;
    font-size: 20px;
  }
  nav {
    display: flex;
    gap: 20px;
  }
  nav a {
    color: #cbd5e1;
    text-decoration: none;
  }
  button {
    padding: 8px 16px;
    border: 0;
    border-radius: 6px;
    background-color: #22c55e;
    color: white;
  }
</style>
<header>
  <div class="logo">Bilimdon</div>
  <nav>
    <a href="#">Darslar</a>
    <a href="#">Testlar</a>
    <a href="#">Reyting</a>
  </nav>
  <button>Kirish</button>
</header>
```

### 4. Xabar qatori · O'rtacha

Chat xabari ro'yxatini yasang: har bir xabarda chapda avatar (48×48px, doira, kichraymaydi — `flex-shrink: 0`), o'ngda matn bloki qolgan hamma joyni egallaydi (`flex: 1`). Matn blokining ichida ism va vaqt bir qatorda, ikki chetda (`space-between`).

```html
<div class="xabar">
  <img src="/static/img/frontend/avatar.svg" alt="Bobur">
  <div class="matn">
    <div class="tepa"><b>Bobur</b><small>14:05</small></div>
    <p>Ertangi darsga nima olib kelish kerak?</p>
  </div>
</div>
```

```solution html
<style>
  .xabar {
    display: flex;
    gap: 12px;
    align-items: flex-start;
    padding: 12px;
    border: 1px solid #e5e7eb;
    border-radius: 12px;
    font-family: Arial, sans-serif;
  }
  .xabar img {
    width: 48px;
    height: 48px;
    border-radius: 50%;
    flex-shrink: 0;
  }
  .matn { flex: 1; }
  .tepa {
    display: flex;
    justify-content: space-between;
    align-items: center;
  }
  .tepa small { color: #9ca3af; }
  .matn p { margin: 4px 0 0; }
</style>
<div class="xabar">
  <img src="/static/img/frontend/avatar.svg" alt="Bobur">
  <div class="matn">
    <div class="tepa"><b>Bobur</b><small>14:05</small></div>
    <p>Ertangi darsga nima olib kelish kerak?</p>
  </div>
</div>
```

### 5. Narxlar jadvali · Qiyin

Uchta tarif kartochkasini flexbox bilan yasang:

* kartochkalar bir qatorda, oralig'i 16px, kerak bo'lsa yangi qatorga o'tadi (`flex-wrap`);
* har bir kartochka `flex: 1` va `min-width: 180px`;
* kartochka ichi ham flex-**ustun**: sarlavha, narx, imkoniyatlar ro'yxati va eng pastda tugma; tugma doim kartochkaning **pastki** qismida turishi uchun ro'yxatga `flex: 1` bering;
* o'rtadagi «Ommabop» kartochka rangli chegara bilan ajralib tursin;
* tugmalar kartochka kengligini to'liq egallasin.

```html
<div class="tariflar">
  <div class="tarif">
    <h3>Boshlang'ich</h3>
    <p class="narx">Bepul</p>
    <ul><li>5 ta dars</li></ul>
    <button>Tanlash</button>
  </div>
  <div class="tarif ommabop">
    <h3>Standart</h3>
    <p class="narx">49 000 so'm</p>
    <ul><li>Barcha darslar</li><li>Topshiriqlar</li><li>Sertifikat</li></ul>
    <button>Tanlash</button>
  </div>
  <div class="tarif">
    <h3>Pro</h3>
    <p class="narx">99 000 so'm</p>
    <ul><li>Barcha darslar</li><li>Ustoz bilan suhbat</li></ul>
    <button>Tanlash</button>
  </div>
</div>
```

```solution html
<style>
  .tariflar {
    display: flex;
    flex-wrap: wrap;
    gap: 16px;
    font-family: Arial, sans-serif;
  }
  .tarif {
    flex: 1;
    min-width: 180px;
    display: flex;
    flex-direction: column;
    padding: 16px;
    border: 2px solid #e5e7eb;
    border-radius: 14px;
  }
  .tarif h3 { margin: 0; }
  .narx {
    font-size: 22px;
    font-weight: bold;
    color: #4f46e5;
  }
  .tarif ul {
    flex: 1;
    padding-left: 18px;
  }
  .tarif button {
    width: 100%;
    padding: 10px;
    border: 0;
    border-radius: 8px;
    background-color: #4f46e5;
    color: white;
  }
  .ommabop {
    border-color: #4f46e5;
    background-color: #eef2ff;
  }
</style>
<div class="tariflar">
  <div class="tarif">
    <h3>Boshlang'ich</h3>
    <p class="narx">Bepul</p>
    <ul><li>5 ta dars</li></ul>
    <button>Tanlash</button>
  </div>
  <div class="tarif ommabop">
    <h3>Standart</h3>
    <p class="narx">49 000 so'm</p>
    <ul><li>Barcha darslar</li><li>Topshiriqlar</li><li>Sertifikat</li></ul>
    <button>Tanlash</button>
  </div>
  <div class="tarif">
    <h3>Pro</h3>
    <p class="narx">99 000 so'm</p>
    <ul><li>Barcha darslar</li><li>Ustoz bilan suhbat</li></ul>
    <button>Tanlash</button>
  </div>
</div>
```
