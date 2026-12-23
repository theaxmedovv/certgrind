---
title: CSS selektorlari va guruhlash
part: asoslar
summary: Selektor turlari; element, id, class selektorlari; element va class birga; universal selektor; guruhlash — vergul bilan; bir elementda bir nechta class
minutes: 20
w3s: css_selectors css_selectors_grouping
---

Selektor CSS qoidasi qaysi HTML elementlariga qo'llanishini aytadi. Bu darsda eng ko'p ishlatiladigan oddiy selektorlar va bir nechta selektorni bitta qoidada guruhlash o'rganiladi.

## Qoidalar

1. **Element** selektori teg nomi bilan yoziladi: `p` — hamma paragraflar.
2. **id** selektori `#` bilan: `#sarlavha` — `id="sarlavha"` bo'lgan bitta element. id raqam bilan boshlanmaydi.
3. **class** selektori `.` bilan: `.markaz` — `class="markaz"` bo'lgan hamma elementlar.
4. Element va class birga: `p.markaz` — faqat `class="markaz"` bo'lgan **paragraflar** (orada probel yo'q).
5. **Universal** selektor `*` — sahifadagi hamma elementlar.
6. Bir xil uslubli selektorlar vergul bilan guruhlanadi: `h1, h2, p { ... }`.

## Selektor turlari

CSS selektorlari besh guruhga bo'linadi:

| Guruh | Misol | Qaysi darsda |
|---|---|---|
| Oddiy selektorlar | `p`, `#id`, `.class`, `*` | shu dars |
| Kombinatorlar | `div p`, `div > p`, `h1 + p` | 19-dars |
| Psevdo-klasslar | `a:hover`, `li:first-child` | 20-dars |
| Psevdo-elementlar | `p::first-line`, `::before` | 21-dars |
| Atribut selektorlari | `a[target]`, `input[type="text"]` | 25-dars |

## Element, id va class

```html
<style>
  p { color: gray; }
  #asosiy { color: red; font-size: 22px; }
  .markaz { text-align: center; color: blue; }
</style>
<p>Oddiy paragraf — element selektori: kulrang.</p>
<p id="asosiy">id="asosiy" — qizil va katta.</p>
<p class="markaz">class="markaz" — ko'k va markazda.</p>
<h3 class="markaz">Sarlavha ham class="markaz" — u ham ko'k va markazda.</h3>
```

* `p` — hamma `<p>` larga ta'sir qildi;
* `#asosiy` — faqat bitta elementga. Paragraf bo'lsa ham, id qoidasi rangni almashtirdi (id aniqroq selektor);
* `.markaz` — class'i bor hamma elementlarga: paragraf ham, sarlavha ham.

### Element va class birga

`p.markaz` — faqat `markaz` class'li paragraflar. `h3.markaz` ga ta'sir qilmaydi:

```html
<style>
  p.markaz { text-align: center; color: red; }
</style>
<h3 class="markaz">Bu sarlavhaga ta'sir qilmadi</h3>
<p class="markaz">Bu paragraf qizil va markazda</p>
```

### Bir elementda bir nechta class

```html
<style>
  p.markaz { text-align: center; }
  p.katta { font-size: 24px; }
</style>
<p class="markaz">Faqat markazda.</p>
<p class="markaz katta">Markazda va katta — ikkala class'ning uslubi.</p>
```

## Universal selektor

`*` sahifadagi hamma elementni tanlaydi. Ko'pincha brauzerning odatiy bo'shliqlarini nolga tushirish yoki `box-sizing` berish uchun ishlatiladi:

```html
<style>
  * {
    color: darkgreen;
    font-family: Arial;
  }
</style>
<h2>Sarlavha</h2>
<p>Paragraf.</p>
<ul><li>Ro'yxat bandi</li></ul>
```

```css
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}
```

## Guruhlash

Bir nechta selektorga bir xil uslub kerak bo'lsa, ular vergul bilan yoziladi. Shunda kod qisqaradi va takrorlanmaydi:

```css
/* Guruhlashsiz — uch marta bir xil */
h1 { text-align: center; color: red; }
h2 { text-align: center; color: red; }
p  { text-align: center; color: red; }

/* Guruhlash bilan — bitta qoida */
h1, h2, p {
  text-align: center;
  color: red;
}
```

```html
<style>
  h1, h2, .eslatma {
    color: #b45309;
    font-family: Georgia;
  }
  h2 { font-style: italic; }
</style>
<h1>Asosiy sarlavha</h1>
<h2>Kichik sarlavha — guruhdagi uslub va o'z kursivi</h2>
<p class="eslatma">Eslatma paragrafi ham guruhda.</p>
<p>Oddiy paragraf guruhga kirmaydi.</p>
```

Guruhdagi umumiy uslubdan keyin har bir selektorga alohida qo'shimcha uslub berish mumkin — bu yerda `h2` kursiv bo'ldi.

## Nima qilish kerak

1. `style.css` faylingizdagi takrorlanadigan qoidalarni toping va ularni vergul bilan guruhlang.
2. Kartochkalar uchun umumiy `.karta` class'ini, muhim kartochka uchun qo'shimcha `.muhim` class'ini yozing.
3. Sahifaning yagona qismlariga (masalan, logo) `id` bering va uslubini `#` bilan yozing.
4. `p.izoh` kabi element+class selektorini bitta joyda ishlating.
5. Fayl boshiga `* { box-sizing: border-box; }` qo'shing.

## O'zingizni tekshiring

```quiz
? `.karta` selektori nimani tanlaydi?
- `id="karta"` bo'lgan elementni
+ `class="karta"` bo'lgan hamma elementlarni
- `<karta>` teglarini
- Hech narsani

? `#menyu` selektori nimani tanlaydi?
+ `id="menyu"` bo'lgan elementni
- `class="menyu"` bo'lgan elementlarni
- Hamma `<menu>` teglarini
- Birinchi `<nav>` ni

? `p.markaz` nimani tanlaydi?
- Hamma paragraflar va hamma `.markaz` elementlarni
+ Faqat `class="markaz"` bo'lgan paragraflarni
- `.markaz` ichidagi paragraflarni
- Hech narsani — bu xato

? Hamma elementlarni tanlaydigan selektor?
- `all`
- `#`
+ `*`
- `.`

? `h1, h2 { color: red; }` nima qiladi?
+ `h1` va `h2` ning ikkalasini qizil qiladi
- Faqat `h1` ichidagi `h2` ni qizil qiladi
- Faqat birinchi `h1` ni qizil qiladi
- Xato beradi

? Elementga ikkita class qanday beriladi?
- `class="a" class="b"`
+ `class="a b"`
- `class="a, b"`
- `class="a.b"`
```

## Topshiriqlar

### 1. Uch xil selektor · Oson

Uchta qoida yozing: hamma `h2` lar to'q ko'k (`navy`); `id="logo"` li element 36px; `.izoh` class'i kulrang va kursiv. Ularni ishlatadigan HTML ham yozing.

```solution html
<style>
  h2 { color: navy; }
  #logo { font-size: 36px; }
  .izoh { color: gray; font-style: italic; }
</style>
<div id="logo">Bilimdon</div>
<h2>Darslar</h2>
<p class="izoh">Har bir darsda 5 ta topshiriq bor.</p>
```

### 2. Guruhlash · Oson

Quyidagi takrorlanadigan qoidalarni bitta guruhlangan qoidaga aylantiring.

```html
<style>
  h1 { font-family: Verdana; color: #0f766e; }
  h3 { font-family: Verdana; color: #0f766e; }
  .tagline { font-family: Verdana; color: #0f766e; }
</style>
<h1>Sarlavha</h1>
<h3>Kichik sarlavha</h3>
<p class="tagline">Shior</p>
```

```solution html
<style>
  h1, h3, .tagline {
    font-family: Verdana;
    color: #0f766e;
  }
</style>
<h1>Sarlavha</h1>
<h3>Kichik sarlavha</h3>
<p class="tagline">Shior</p>
```

### 3. Faqat paragraflar · O'rtacha

`class="muhim"` uchta elementda bor: `h3`, `p` va `li`. Faqat paragrafni qizil va qalin qiling, `h3` va `li` ga tegmang.

```solution html
<style>
  p.muhim { color: red; font-weight: bold; }
</style>
<h3 class="muhim">Sarlavha</h3>
<p class="muhim">Bu paragraf qizil va qalin.</p>
<ul><li class="muhim">Ro'yxat bandi</li></ul>
```

### 4. Kombinatsiyalangan class'lar · O'rtacha

Uchta class yozing: `.xabar` (padding 10px, chegara 1px kulrang), `.yashil` (fon `#dcfce7`), `.qalin` (`font-weight: bold`). To'rtta paragraf: faqat xabar; xabar+yashil; xabar+qalin; uchala class.

```solution html
<style>
  .xabar { padding: 10px; border: 1px solid gray; margin-bottom: 6px; }
  .yashil { background-color: #dcfce7; }
  .qalin { font-weight: bold; }
</style>
<p class="xabar">Oddiy xabar</p>
<p class="xabar yashil">Yashil xabar</p>
<p class="xabar qalin">Qalin xabar</p>
<p class="xabar yashil qalin">Yashil va qalin xabar</p>
```

### 5. Sahifa uslubi · Qiyin

Sahifa uchun CSS yozing:

* `*` — hamma elementlarda shrift `Arial`;
* `h1, h2` guruhi — rang `#1e40af`;
* `h1` alohida — markazda;
* `#kirish` — fon `#eff6ff`, padding 12px;
* `.eslatma` — chap chegara 4px `#f59e0b`, padding-left 8px;
* `li.bajarildi` — matn ustidan chizilgan (`text-decoration: line-through`), kulrang.

Hamma selektorlarni ishlatadigan HTML yozing.

```solution html
<style>
  * { font-family: Arial; }
  h1, h2 { color: #1e40af; }
  h1 { text-align: center; }
  #kirish { background-color: #eff6ff; padding: 12px; }
  .eslatma { border-left: 4px solid #f59e0b; padding-left: 8px; }
  li.bajarildi { text-decoration: line-through; color: gray; }
</style>
<h1>Vazifalar</h1>
<p id="kirish">Bugungi vazifalar ro'yxati.</p>
<h2>Uy vazifasi</h2>
<ul>
  <li class="bajarildi">Matematika</li>
  <li>Ona tili</li>
  <li>Ingliz tili</li>
</ul>
<p class="eslatma">Ertaga dars soat 8:30 da.</p>
```
