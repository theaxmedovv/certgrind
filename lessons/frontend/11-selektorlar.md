---
title: Selektorlar
part: css-asoslari
summary: Teg, klass va id selektorlari, guruh va kombinatorlar, atribut selektorlari, psevdo-klasslar (:hover, :nth-child), psevdo-elementlar, aniqlik
minutes: 30
---

Selektor CSS'ga **qaysi** elementlarni bezash kerakligini aytadi. Hozircha `p` yoki `h1` kabi teg nomlaridan foydalandik — bu barcha paragraflarni bir xil qiladi. Lekin ko'pincha faqat **bitta** tugmani, faqat menyudagi havolalarni yoki faqat sichqoncha ustida turgan elementni bezash kerak bo'ladi. Buning uchun selektorlarning o'nlab turi bor.

## Qoidalar

1. `p` — barcha `<p>` lar; `.nom` — `class="nom"` bo'lgan **barcha** elementlar; `#nom` — `id="nom"` bo'lgan **bitta** element.
2. Bezash uchun asosan **klasslardan** foydalaning. `id` — havola langarlari (`#bolim`) va formadagi `label` uchun.
3. Bitta elementda bir nechta klass bo'lishi mumkin, ular probel bilan yoziladi: `class="tugma katta"`.
4. Klass nomi kichik lotin harflari, raqam va defisdan iborat, raqam bilan boshlanmaydi: `.asosiy-tugma` ✅, `.2-tugma` ❌.
5. Vergul — guruh (`h1, h2` — ikkalasi), probel — ichidagi (`nav a` — `nav` ichidagi barcha `a`), `>` — bevosita bola (`ul > li`).
6. Psevdo-klass elementning **holatini** tanlaydi (`:hover`, `:focus`, `:first-child`), psevdo-element esa uning **bir qismini** (`::before`, `::first-letter`).
7. Bir elementga bir nechta qoida tegsa, **aniqroq** selektor g'olib: `id` > klass > teg. Aniqligi teng bo'lsa — keyinroq yozilgani.
8. `!important` dan qoching: u kaskadni buzadi va xatoni topishni qiyinlashtiradi. Uning o'rniga aniqroq selektor yozing.

## Teg, klass va id

```html
<style>
  p { color: #555; }
  .muhim { color: crimson; font-weight: bold; }
  #salom { background-color: gold; }
</style>

<p>Oddiy paragraf.</p>
<p class="muhim">Muhim paragraf — klass bilan.</p>
<p>Yana oddiy paragraf.</p>
<p class="muhim" id="salom">Muhim va noyob — klass ham, id ham bor.</p>
```

* `p` — barcha paragraflar kulrang;
* `.muhim` — nuqta bilan boshlanadi, `class="muhim"` bo'lgan hamma elementni tanlaydi. Bitta klassni istalgancha elementga berish mumkin;
* `#salom` — panjara (`#`) bilan boshlanadi va `id="salom"` bo'lgan yagona elementni tanlaydi.

## Bir nechta klass

Klasslarni «lego» kabi birlashtirish mumkin: bitta umumiy klass va qo'shimcha o'zgartiruvchi klasslar.

```html
<style>
  .tugma { padding: 8px 16px; border: 0; color: white; background-color: gray; font-size: 16px; }
  .asosiy { background-color: royalblue; }
  .xavfli { background-color: crimson; }
  .katta { font-size: 22px; }
</style>

<button class="tugma">Oddiy</button>
<button class="tugma asosiy">Saqlash</button>
<button class="tugma xavfli">O'chirish</button>
<button class="tugma asosiy katta">Katta tugma</button>
```

Barcha tugmalar `.tugma` dan umumiy ko'rinishni oladi, rang va o'lchamni qo'shimcha klasslar o'zgartiradi.

## Guruh va kombinatorlar

| Selektor | Nomi | Nimani tanlaydi |
|---|---|---|
| `h1, h2, h3` | guruh | barcha `h1`, `h2` va `h3` larni |
| `nav a` | avlod (descendant) | `nav` ichidagi **barcha** `a` larni (qanchalik chuqurda bo'lmasin) |
| `ul > li` | bola (child) | `ul` ning **bevosita** bolasi bo'lgan `li` larni |
| `h2 + p` | qo'shni | `h2` dan **darhol keyin** kelgan `p` ni |
| `*` | universal | barcha elementlarni |

```html
<style>
  h1, h2 { font-family: Georgia, serif; color: teal; }
  nav a { color: white; background-color: teal; padding: 4px 8px; }
  .royxat > li { color: darkorange; }
  h2 + p { font-style: italic; }
</style>

<h1>Sarlavha</h1>
<nav><a href="#">Bosh sahifa</a> <a href="#">Aloqa</a></nav>
<h2>Kichik sarlavha</h2>
<p>Bu paragraf h2 dan darhol keyin — kursiv.</p>
<p>Bu esa yo'q.</p>
<ul class="royxat">
  <li>Bevosita bola — to'q sariq</li>
  <li>Ichki ro'yxati bor band
    <ul>
      <li>Nevara — rangi o'zgarmaydi</li>
    </ul>
  </li>
</ul>
```

## Atribut selektorlari

Elementni atributi bo'yicha tanlash mumkin — ayniqsa formalar va havolalar uchun qulay:

```html
<style>
  input[type="text"] { border: 2px solid royalblue; }
  input[type="password"] { border: 2px solid crimson; }
  a[target="_blank"] { color: green; }
  a[href^="mailto:"] { color: darkorange; }
</style>

<p><input type="text" placeholder="Login"> <input type="password" placeholder="Parol"></p>
<p><a href="https://uz.wikipedia.org" target="_blank" rel="noopener">Yangi oynada ochiladi</a></p>
<p><a href="mailto:info@example.uz">Pochta havolasi</a></p>
```

* `[type="text"]` — atribut aynan shu qiymatga teng;
* `[href^="mailto:"]` — qiymat shu matn bilan **boshlanadi** (`^=`).

## Psevdo-klasslar: holat va o'rin

Psevdo-klass ikki nuqta `:` bilan yoziladi va elementning holatini yoki o'rnini tanlaydi:

```html
<style>
  a:hover { color: crimson; }
  input:focus { background-color: lightyellow; outline: 2px solid gold; }
  li:first-child { font-weight: bold; }
  li:last-child { color: gray; }
  li:nth-child(even) { background-color: #eef; }
  li:not(.yopiq) { text-decoration: underline; }
</style>

<p><a href="#">Sichqonchani ustimga olib keling</a></p>
<p><input type="text" placeholder="Meni bosing"></p>
<ul>
  <li>Birinchi</li>
  <li>Ikkinchi</li>
  <li class="yopiq">Uchinchi (yopiq)</li>
  <li>To'rtinchi</li>
  <li>Oxirgi</li>
</ul>
```

| Psevdo-klass | Qachon ishlaydi |
|---|---|
| `:hover` | sichqoncha element ustida turganda |
| `:focus` | element tanlanganda (maydonga yozish boshlanganda) |
| `:active` | element bosilib turgan paytda |
| `:first-child` / `:last-child` | element ota ichida birinchi / oxirgi bo'lsa |
| `:nth-child(2)` | ikkinchi bola; `odd` — toqlar, `even` — juftlar, `3n` — har uchinchisi |
| `:not(.klass)` | shu klassi **yo'q** elementlar |

## Psevdo-elementlar: qo'shimcha qism

Psevdo-element ikki marta ikki nuqta `::` bilan yoziladi va elementning bir qismini bezaydi yoki unga yangi qism qo'shadi:

```html
<style>
  .eslatma::before { content: "💡 "; }
  .narx::after { content: " so'm"; color: gray; }
  .ertak::first-letter { font-size: 40px; color: darkred; font-weight: bold; }
  p::selection { background-color: gold; }
</style>

<p class="eslatma">Har kuni 20 daqiqa kod yozing.</p>
<p class="narx">25 000</p>
<p class="ertak">Bir bor ekan, bir yo'q ekan, qadim zamonda bir dono podshoh bo'lgan ekan.</p>
<p>Shu matnni sichqoncha bilan belgilab ko'ring.</p>
```

* `::before` va `::after` — element mazmunidan oldin/keyin qo'shimcha matn qo'yadi. Ular uchun `content` xususiyati majburiy;
* `::first-letter` — birinchi harf (kitoblardagi kabi bosh harf);
* `::selection` — sichqoncha bilan belgilangan matn.

## Aniqlik: qaysi qoida kuchliroq?

Bir elementga bir nechta qoida tegsa, brauzer har bir selektorning **aniqligini** (specificity) hisoblaydi. Uni uch xonali «ball» deb tasavvur qiling:

| Selektor | Ball (id – klass – teg) |
|---|---|
| `p` | 0 – 0 – 1 |
| `.muhim` | 0 – 1 – 0 |
| `p.muhim` | 0 – 1 – 1 |
| `#salom` | 1 – 0 – 0 |
| `#salom p.muhim` | 1 – 1 – 1 |

Ballar chapdan solishtiriladi: bitta `id` istalgancha klassdan kuchli. Klasslar, atributlar (`[type]`) va psevdo-klasslar (`:hover`) bir xil ustunda sanaladi.

```html
<style>
  #matn { color: green; }
  .rangli { color: blue; }
  p { color: red; }
</style>
<p id="matn" class="rangli">Men yashilman: id eng kuchli, garchi u eng birinchi yozilgan bo'lsa ham.</p>
<p class="rangli">Men ko'kman: klass tegdan kuchli.</p>
<p>Men qizilman.</p>
```

## Nima qilish kerak

1. Oldingi darsdagi sahifangizni oching. Bir xil ko'rinishi kerak bo'lgan elementlarga bitta klass bering (masalan, barcha kartochkalarga `class="karta"`).
2. `style.css` da shu klass uchun qoida yozing.
3. Menyu havolalarini `nav a` selektori bilan bezang va `nav a:hover` bilan sichqoncha ustidagi holatini qo'shing.
4. Ro'yxatning juft qatorlarini `li:nth-child(even)` bilan boshqa fonga bo'yang.
5. Formadagi maydonlarga `input:focus` uslubini qo'shing.
6. `F12` → **Elements** → **Styles** da bir elementni tanlang: qaysi qoidalar ustidan chizilgan (yutqazgan)? Nima uchun?

## O'zingizni tekshiring

```quiz
? `class="karta"` bo'lgan elementlarni qaysi selektor tanlaydi?
- `#karta`
+ `.karta`
- `karta`
- `*karta`

? `nav a` selektori nimani tanlaydi?
- `nav` va barcha `a` elementlarni
+ `nav` ichidagi barcha `a` elementlarni
- Faqat `nav` ning bevosita bolasi bo'lgan `a` larni
- `nav` dan keyin kelgan `a` ni
> Probel — «ichida, istalgan chuqurlikda». Bevosita bola uchun `nav > a`.

? Sichqoncha ustida turgan havolani qanday tanlaymiz?
+ `a:hover`
- `a::hover`
- `a.hover`
- `a[hover]`

? Paragraf qaysi rangda bo'ladi?
| <style>
|   #xabar { color: green; }
|   .xabar { color: blue; }
| </style>
| <p id="xabar" class="xabar">Salom</p>
+ Yashil
- Ko'k
- Qora
- Yashil va ko'k aralash
> `id` selektori klassdan aniqroq — keyin yozilgan bo'lsa ham klass yutqazadi.

? Ro'yxatning faqat juft bandlarini qaysi selektor tanlaydi?
- `li:even`
- `li:nth(2)`
+ `li:nth-child(even)`
- `li + li`

? `::before` psevdo-elementi ishlashi uchun qaysi xususiyat majburiy?
- `display`
+ `content`
- `color`
- `before`
```

## Topshiriqlar

### 1. Klass va id · Oson

Ikkita paragrafga `muhim` klassini bering va ularni qalin hamda qizil qiling. Sarlavhaga `asosiy-sarlavha` id sini bering va uni markazga tekislang.

```html
<h1>E'lon</h1>
<p>Ertaga darslar soat 9:00 da boshlanadi.</p>
<p>Sport kiyimini unutmang.</p>
<p>Kutubxona soat 17:00 gacha ishlaydi.</p>
```

```solution html
<style>
  #asosiy-sarlavha { text-align: center; }
  .muhim { color: red; font-weight: bold; }
</style>
<h1 id="asosiy-sarlavha">E'lon</h1>
<p class="muhim">Ertaga darslar soat 9:00 da boshlanadi.</p>
<p class="muhim">Sport kiyimini unutmang.</p>
<p>Kutubxona soat 17:00 gacha ishlaydi.</p>
```

### 2. Zebra ro'yxat · Oson

Ro'yxatning toq bandlari bitta, juft bandlari boshqa fon rangida bo'lsin, birinchi band esa qalin.

```html
<ul>
  <li>Dushanba — Matematika</li>
  <li>Seshanba — Ona tili</li>
  <li>Chorshanba — Informatika</li>
  <li>Payshanba — Fizika</li>
  <li>Juma — Tarix</li>
</ul>
```

```solution html
<style>
  li:nth-child(odd) { background-color: #e0f2fe; }
  li:nth-child(even) { background-color: #fef3c7; }
  li:first-child { font-weight: bold; }
</style>
<ul>
  <li>Dushanba — Matematika</li>
  <li>Seshanba — Ona tili</li>
  <li>Chorshanba — Informatika</li>
  <li>Payshanba — Fizika</li>
  <li>Juma — Tarix</li>
</ul>
```

### 3. Menyu holatlari · O'rtacha

Menyuni bezang: barcha havolalar oq, to'q fonda; sichqoncha ustida (`:hover`) fon rangi o'zgarsin; joriy sahifa havolasi (`faol` klassi) sariq fonda qora matn bilan ajralib tursin. HTML'ga faqat `class="faol"` qo'shishingiz mumkin.

```html
<nav>
  <a href="#">Bosh sahifa</a>
  <a href="#">Darslar</a>
  <a href="#">Aloqa</a>
</nav>
```

```solution html
<style>
  nav { background-color: #1f2937; padding: 8px; }
  nav a { color: white; padding: 6px 12px; text-decoration: none; }
  nav a:hover { background-color: #4b5563; }
  nav a.faol { background-color: gold; color: black; }
</style>
<nav>
  <a href="#">Bosh sahifa</a>
  <a href="#" class="faol">Darslar</a>
  <a href="#">Aloqa</a>
</nav>
```

### 4. Forma uslublari · O'rtacha

Formani faqat atribut va psevdo-klass selektorlari bilan bezang: matn va email maydonlari ko'k chegarali, parol maydoni qizil chegarali; tanlangan maydonning (`:focus`) foni och sariq; majburiy maydon yozuvlariga (`label.majburiy`) `::after` yordamida qizil yulduzcha qo'shilsin.

```html
<form>
  <p><label class="majburiy" for="ism">Ism</label> <input type="text" id="ism" required></p>
  <p><label class="majburiy" for="pochta">Email</label> <input type="email" id="pochta" required></p>
  <p><label for="parol">Parol</label> <input type="password" id="parol"></p>
</form>
```

```solution html
<style>
  input[type="text"], input[type="email"] { border: 2px solid royalblue; }
  input[type="password"] { border: 2px solid crimson; }
  input:focus { background-color: lightyellow; }
  label.majburiy::after { content: " *"; color: red; }
</style>
<form>
  <p><label class="majburiy" for="ism">Ism</label> <input type="text" id="ism" required></p>
  <p><label class="majburiy" for="pochta">Email</label> <input type="email" id="pochta" required></p>
  <p><label for="parol">Parol</label> <input type="password" id="parol"></p>
</form>
```

### 5. Aniqlik jumbog'i · Qiyin

Quyidagi kodda `.tanlangan` qoidasi ishlamayapti: «Nok» yashil bo'lishi kerak edi. **HTML'ni o'zgartirmasdan va `!important` siz** CSS'ni shunday tuzating:

* «Nok» (`tanlangan`) — yashil va qalin, oldida `::before` bilan «✓ » belgisi;
* birinchi band — kursiv, oxirgi band — kulrang;
* sichqoncha ustidagi istalgan band — to'q sariq fonda;
* izohda `.tanlangan` nega yutqazganini va yangi selektoringiz aniqligini (id – klass – teg) yozing.

```html
<style>
  #mevalar li { color: #334155; }
  .tanlangan { color: green; font-weight: bold; }
</style>
<ul id="mevalar">
  <li>Olma</li>
  <li class="tanlangan">Nok</li>
  <li>Uzum</li>
  <li>Anor</li>
</ul>
```

```solution html
<style>
  /* #mevalar li aniqligi: 1-0-1, .tanlangan esa atigi 0-1-0 — shuning uchun id'li qoida yutardi.
     Yechim: aniqroq selektor #mevalar .tanlangan (1-1-0) — u 1-0-1 dan kuchli. */
  #mevalar li { color: #334155; }
  #mevalar .tanlangan { color: green; font-weight: bold; }
  #mevalar .tanlangan::before { content: "✓ "; }
  #mevalar li:first-child { font-style: italic; }
  #mevalar li:last-child { color: gray; }
  #mevalar li:hover { background-color: orange; }
</style>
<ul id="mevalar">
  <li>Olma</li>
  <li class="tanlangan">Nok</li>
  <li>Uzum</li>
  <li>Anor</li>
</ul>
```
