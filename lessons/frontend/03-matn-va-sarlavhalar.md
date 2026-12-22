---
title: Matn va sarlavhalar
part: html-asoslari
summary: h1–h6 sarlavhalar, paragraf, qalin va kursiv matn, iqtibos, kod, maxsus belgilar (&lt;, &copy; kodlari)
minutes: 25
---

Har qanday sahifaning asosiy qismi — matn. HTML'da matnni shunchaki yozib qo'ymaymiz: qaysi qismi sarlavha, qaysi qismi muhim, qaysi biri iqtibos ekanini teglar bilan **belgilaymiz**. Shunda brauzer, qidiruv tizimlari va ko'zi ojizlar uchun ekran o'quvchi dasturlar matnni to'g'ri tushunadi.

## Qoidalar

1. Sarlavhalar 6 darajali: `<h1>` — eng muhim, `<h6>` — eng kichik. Sahifada **bitta** `<h1>` bo'lsin — u sahifaning asosiy mavzusi.
2. Sarlavha darajalarini **sakrab o'tmang**: `<h1>` dan keyin `<h2>`, undan keyin `<h3>` keladi (`<h1>` dan to'g'ri `<h4>` ga emas).
3. Sarlavhani matnni kattalashtirish uchun ishlatmang — o'lchamni CSS bilan o'zgartiramiz. Sarlavha — ma'no uchun.
4. Har bir matn bo'lagi `<p>` ichida bo'ladi. Bo'sh joy uchun bo'sh `<p></p>` yoki ko'p `<br>` qo'ymang.
5. Muhim so'z uchun `<strong>`, urg'u uchun `<em>` ishlating (`<b>` va `<i>` faqat ko'rinish uchun).
6. HTML'ning o'z belgilarini (`<`, `>`, `&`) matnda ko'rsatish uchun maxsus kodlar yoziladi: `&lt;`, `&gt;`, `&amp;`.
7. Kod parchasi uchun `<code>`, probel va qatorlari saqlanishi kerak bo'lgan matn uchun `<pre>`.

## Sarlavhalar: h1 dan h6 gacha

```html
<h1>O'zbekiston</h1>
<h2>Shaharlar</h2>
<h3>Toshkent</h3>
<h4>Tumanlar</h4>
<h5>Chilonzor</h5>
<h6>15-mavze</h6>
```

Sarlavhalar kitob mundarijasiga o'xshaydi: `<h1>` — kitob nomi, `<h2>` — boblar, `<h3>` — bob ichidagi bo'limlar. Qidiruv tizimlari sahifa nima haqida ekanini aynan sarlavhalardan biladi.

```html
<h1>Mening sevimli hayvonlarim</h1>
<p>Men uyda ikki xil hayvon boqaman.</p>

<h2>Mushuk</h2>
<p>Mushugimning ismi Momiq. U sut ichishni yaxshi ko'radi.</p>

<h2>To'tiqush</h2>
<p>To'tiqushim «salom» degan so'zni ayta oladi.</p>
```

## Paragraf, qator va chiziq

* `<p>` — paragraf. Brauzer paragraflar orasiga avtomatik bo'sh joy qo'yadi;
* `<br>` — paragraf ichida yangi qatorga o'tish (she'r, manzil uchun qulay);
* `<hr>` — mavzu o'zgarganini bildiruvchi chiziq.

```html
<p>Bahor keldi, qushlar sayrar,<br>
Daraxtlarda kurtak bor.<br>
Dalalarda bolalar<br>
Varrak uchirib, qiyqirar.</p>
<hr>
<p>She'rdan keyingi oddiy paragraf.</p>
```

## Matnni belgilash

| Teg | Natija | Qachon ishlatiladi |
|---|---|---|
| `<strong>` | **qalin** | Muhim, jiddiy so'z: «**Diqqat!**» |
| `<em>` | *kursiv* | Urg'u: «Men *bugun* boraman» |
| `<mark>` | sariq fon | Qidirilgan yoki ajratilgan so'z |
| `<small>` | kichik matn | Izoh, mualliflik huquqi |
| `<del>` / `<ins>` | ustidan chizilgan / tagiga chizilgan | Eski va yangi narx, tuzatish |
| `<sub>` / `<sup>` | pastki / yuqori indeks | H₂O, x² |

```html
<p><strong>Diqqat!</strong> Ertaga dars <em>soat 9 da</em> boshlanadi.</p>
<p>Lug'atdagi so'z: <mark>algoritm</mark> — masalani yechish ketma-ketligi.</p>
<p>Narxi: <del>50 000</del> <ins>35 000</ins> so'm</p>
<p>Suv formulasi: H<sub>2</sub>O. Kvadrat yuzi: a<sup>2</sup></p>
<p><small>© 2026 Bilimdon. Barcha huquqlar himoyalangan.</small></p>
```

!!! info "strong va b farqi"
    `<b>` va `<i>` ham matnni qalin va kursiv qiladi, lekin hech qanday ma'no bermaydi. `<strong>` esa «bu muhim» deydi: ekran o'quvchi dasturlar uni boshqacha ohangda o'qiydi. Shuning uchun `<strong>` va `<em>` afzal.

## Iqtibos va kod

`<blockquote>` — boshqa manbadan olingan katta iqtibos, `<q>` — gap ichidagi qisqa iqtibos (brauzer qo'shtirnoqni o'zi qo'yadi), `<cite>` — asar nomi.

```html
<blockquote>
  <p>Bilim — eng katta boylik.</p>
</blockquote>
<p>Ustozimiz aytganidek, <q>takrorlash — o'qishning onasi</q>.</p>
<p><cite>O'tkan kunlar</cite> — Abdulla Qodiriyning romani.</p>
```

`<code>` — matn ichidagi kod parchasi (monospace shriftda chiqadi). `<pre>` esa ichidagi probel va qatorlarni **o'zgartirmasdan** ko'rsatadi:

```html
<p>Sarlavha uchun <code>h1</code> tegidan foydalaning.</p>
<pre>
  *
 ***
*****
  |
</pre>
```

## Maxsus belgilar

`<` belgisi brauzer uchun «teg boshlanyapti» degani. Uni matn sifatida ko'rsatish uchun **belgi kodi** (entity) yoziladi: `&` bilan boshlanib, `;` bilan tugaydi.

| Kod | Belgi | Ma'nosi |
|---|---|---|
| `&lt;` | < | kichik (less than) |
| `&gt;` | > | katta (greater than) |
| `&amp;` | & | «va» belgisi |
| `&quot;` | " | qo'shtirnoq |
| `&copy;` | © | mualliflik belgisi |
| `&nbsp;` | (probel) | uzilmaydigan probel — so'zlar qatorda ajralmaydi |

```html
<p>Paragraf tegi shunday yoziladi: &lt;p&gt;</p>
<p>5 &lt; 8 va 10 &gt; 3</p>
<p>Tom &amp; Jerry</p>
<p>&copy; 2026 Mening saytim</p>
<p>Narxi: 25&nbsp;000&nbsp;so'm</p>
```

## Nima qilish kerak

1. Yangi `matn.html` faylini oching va skeletni yozing (`!` + `Tab`).
2. Sevimli mavzuingiz (sport, hayvonlar, kitoblar…) haqida sahifa rejasini tuzing: bitta asosiy mavzu va 2–3 ta bo'lim.
3. Asosiy mavzuni `<h1>`, bo'limlarni `<h2>` bilan yozing; har bir bo'lim ostiga 1–2 ta `<p>`.
4. Har bir bo'limda bitta muhim so'zni `<strong>`, bittasini `<em>` bilan belgilang.
5. Sahifa oxiriga `<hr>` va `<small>` ichida `&copy;` belgisi bilan mualliflik qatorini qo'shing.
6. Brauzerda oching va `F12` → **Elements** da sarlavhalar tartibini tekshiring: daraja sakrab ketmaganmi?

## O'zingizni tekshiring

```quiz
? Sahifada nechta `<h1>` bo'lishi tavsiya etiladi?
+ Bitta
- Ikkita
- Har bir bo'limda bittadan
- Cheklov yo'q, qancha ko'p bo'lsa shuncha yaxshi
> `<h1>` — sahifaning asosiy mavzusi, u bitta bo'ladi. Bo'limlar uchun `<h2>`.

? `<h2>` dan keyin kelgan kichik bo'lim qaysi teg bilan yoziladi?
- `<h1>`
+ `<h3>`
- `<h5>`
- `<p>`
> Darajalar ketma-ket tushadi: h1 → h2 → h3.

? Matnda «bu juda muhim» ma'nosini beruvchi teg qaysi?
- `<b>`
+ `<strong>`
- `<mark>`
- `<big>`

? Ekranda `<p>` yozuvini ko'rsatish uchun HTML'da nima yoziladi?
- `<p>`
- `"<p>"`
+ `&lt;p&gt;`
- `/p/`
> `&lt;` — `<` belgisi, `&gt;` — `>` belgisi.

? Brauzer bu kodni qanday ko'rsatadi?
| <p>x<sup>2</sup> + 1</p>
+ x² + 1 (2 yuqorida, kichik)
- x2 + 1
- x₂ + 1 (2 pastda)
- `x<sup>2</sup> + 1`

? Probel va yangi qatorlar saqlanib qolishi uchun qaysi teg kerak?
- `<p>`
- `<code>`
+ `<pre>`
- `<br>`
```

## Topshiriqlar

### 1. Gazeta sarlavhasi · Oson

«Maktab gazetasi» sahifasi: `<h1>` — gazeta nomi, `<h2>` — bitta yangilik sarlavhasi, ostida yangilik matni (`<p>`). Matndagi eng muhim so'zni `<strong>` bilan ajrating.

```solution html
<h1>Maktab gazetasi</h1>
<h2>Bizning jamoa g'alaba qozondi!</h2>
<p>Kecha bo'lib o'tgan tuman olimpiadasida maktabimiz jamoasi <strong>birinchi o'rinni</strong> egalladi.</p>
```

### 2. Belgilar · Oson

Quyidagi gaplarni ekranda aynan shunday ko'rinadigan qilib yozing (belgi kodlaridan foydalaning):

```text
<h1> — eng katta sarlavha tegi
3 < 5 & 5 > 3
© 2026 Mening sahifam
```

```solution html
<p>&lt;h1&gt; — eng katta sarlavha tegi</p>
<p>3 &lt; 5 &amp; 5 &gt; 3</p>
<p>&copy; 2026 Mening sahifam</p>
```

### 3. Retsept · O'rtacha

Sevimli taomingiz retsepti sahifasini yozing: `<h1>` — taom nomi; `<h2>Masalliqlar</h2>` va `<h2>Tayyorlanishi</h2>` bo'limlari. Masalliqlarni bitta paragrafda `<br>` bilan alohida qatorlarga yozing, tayyorlash bosqichlarini alohida paragraflarga. Bitta ogohlantirishni `<strong>`, pishirish vaqtini `<mark>` bilan belgilang. Oxirida `<small>` bilan retsept muallifini yozing.

```solution html
<h1>Palov</h1>
<h2>Masalliqlar</h2>
<p>Guruch — 500 g<br>
Go'sht — 400 g<br>
Sabzi — 500 g<br>
Piyoz — 2 dona<br>
Yog' — 100 ml</p>
<h2>Tayyorlanishi</h2>
<p>Qozonda yog'ni qizdiring, go'shtni qovuring. <strong>Ehtiyot bo'ling: yog' sachraydi!</strong></p>
<p>Piyoz va sabzini qo'shib, zirvak tayyorlang.</p>
<p>Guruchni soling, suv quying va <mark>40 daqiqa</mark> damlang.</p>
<p><small>Retsept muallifi: buvim</small></p>
```

### 4. Kitobdan iqtibos · O'rtacha

«Sevimli iqtiboslarim» sahifasi: `<h1>` sarlavha va ikkita iqtibos. Har biri `<blockquote>` ichida, undan keyin muallif va asar nomi (`<cite>` bilan). Iqtiboslar orasida `<hr>` bo'lsin. Kirish gapida bitta qisqa iqtibosni `<q>` bilan yozing.

```solution html
<h1>Sevimli iqtiboslarim</h1>
<p>Bobom doim aytadi: <q>kitob — eng yaxshi do'st</q>.</p>
<blockquote>
  <p>Ilm olish — beshikdan to qabrgacha farz.</p>
</blockquote>
<p>— Xalq maqoli</p>
<hr>
<blockquote>
  <p>Kimki birovga choh qazisa, unga o'zi yiqilur.</p>
</blockquote>
<p>— Alisher Navoiy, <cite>Mahbub ul-qulub</cite></p>
```

### 5. Dars konspekti · Qiyin

HTML darsi uchun to'liq konspekt sahifasi yarating (to'liq skelet bilan). Talablar:

* `<h1>` — «HTML: matn teglari», ostida ikkita `<h2>` bo'lim: «Sarlavhalar» va «Maxsus belgilar»;
* «Sarlavhalar» bo'limida `<h3>` bilan ikkita kichik bo'lim: «h1 tegi» va «h2 tegi», har birida tushuntirish;
* tushuntirishlarda teg nomlari `<code>` ichida, teglarning o'zi esa belgi kodlari bilan yozilsin (`&lt;h1&gt;`);
* «Maxsus belgilar» bo'limida `<pre>` ichida kichik jadvalcha: kod va u beradigan belgi;
* bitta muhim qoida `<strong>`, bitta atama `<em>` bilan;
* sahifa oxirida `<hr>` va `<small>` ichida `&copy;` bilan mualliflik qatori.

```solution html
<!DOCTYPE html>
<html lang="uz">
  <head>
    <meta charset="UTF-8">
    <title>HTML: matn teglari</title>
  </head>
  <body>
    <h1>HTML: matn teglari</h1>

    <h2>Sarlavhalar</h2>
    <h3>h1 tegi</h3>
    <p><code>&lt;h1&gt;</code> — sahifaning asosiy sarlavhasi. <strong>Sahifada faqat bitta h1 bo'ladi.</strong></p>
    <h3>h2 tegi</h3>
    <p><code>&lt;h2&gt;</code> — bo'lim sarlavhasi. Bo'limlar sahifaning <em>tuzilmasini</em> hosil qiladi.</p>

    <h2>Maxsus belgilar</h2>
    <pre>
Kod       Belgi
&amp;lt;      &lt;
&amp;gt;      &gt;
&amp;amp;     &amp;
&amp;copy;    &copy;
    </pre>

    <hr>
    <p><small>&copy; 2026 Aziza Karimova</small></p>
  </body>
</html>
```
