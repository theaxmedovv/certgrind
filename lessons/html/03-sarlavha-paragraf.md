---
title: Sarlavhalar va paragraflar
part: asoslar
summary: h1 dan h6 gacha sarlavhalar, sarlavha o'lchami, paragraf p, bo'shliqlar, hr chiziq, br yangi qator, pre — matnni o'z holicha ko'rsatish
minutes: 20
w3s: html_headings html_paragraphs
---

Sarlavhalar sahifaning tuzilishini ko'rsatadi: qaysi mavzu asosiy, qaysi biri uning ichidagi kichik bo'lim. Paragraflar esa oddiy matnni bo'laklarga bo'ladi.

## Qoidalar

1. Sarlavhalar 6 xil: `<h1>` — eng muhim (eng katta), `<h6>` — eng kam muhim (eng kichik).
2. Sahifada bitta `<h1>` bo'lsin — bu sahifaning asosiy mavzusi. Keyin tartib bilan `<h2>`, `<h3>` va hokazo.
3. Sarlavhani matnni katta yoki qalin qilish uchun ishlatmang. Buning uchun CSS bor.
4. Paragraf `<p>` bilan yoziladi. Brauzer har bir paragrafdan oldin va keyin bo'sh joy qo'shadi.
5. HTML kodidagi ortiqcha probellar va yangi qatorlar ko'rinmaydi. Yangi qator uchun `<br>`, mavzuni ajratish uchun `<hr>` ishlatiladi.
6. Matnni kodda qanday yozilgan bo'lsa shunday (probel va qatorlari bilan) ko'rsatish uchun `<pre>` ishlatiladi.

## Sarlavhalar: h1 — h6

```html
<h1>1-darajali sarlavha</h1>
<h2>2-darajali sarlavha</h2>
<h3>3-darajali sarlavha</h3>
<h4>4-darajali sarlavha</h4>
<h5>5-darajali sarlavha</h5>
<h6>6-darajali sarlavha</h6>
```

Qidiruv tizimlari (Google) sahifa mazmunini sarlavhalarga qarab aniqlaydi. Foydalanuvchilar ham sahifani avval sarlavhalar bo'yicha ko'zdan kechiradi. Shuning uchun sarlavhalar mazmunni to'g'ri aks ettirsin.

Sarlavhalar daraja bo'yicha tartiblanadi — xuddi kitobdagi bob va bo'limlardek:

```html
<h1>O'zbekiston</h1>
<h2>Shaharlar</h2>
<h3>Toshkent</h3>
<p>Poytaxt.</p>
<h3>Samarqand</h3>
<p>Qadimiy shahar.</p>
<h2>Daryolar</h2>
<p>Amudaryo va Sirdaryo.</p>
```

### Sarlavha o'lchami

Har bir sarlavhaning standart o'lchami bor. Uni `style` atributidagi `font-size` bilan o'zgartirish mumkin:

```html
<h1 style="font-size: 60px;">Katta sarlavha</h1>
<h1>Odatdagi h1</h1>
```

## Paragraflar

`<p>` — paragraf. U doim yangi qatordan boshlanadi:

```html
<p>Bu birinchi paragraf.</p>
<p>Bu ikkinchi paragraf.</p>
<p>Bu paragraf
kodda bir nechta
qatorga yozilgan, lekin      brauzer uni bir qator qilib
ko'rsatadi.</p>
```

Oxirgi paragrafda ko'rinib turibdiki, kodda qatorlarni bo'lish yoki ko'p probel qo'yish natijaga ta'sir qilmaydi.

## hr, br va pre

| Teg | Nima qiladi |
|---|---|
| `<hr>` | Gorizontal chiziq: mavzu o'zgarganini bildiradi |
| `<br>` | Yangi qator: yangi paragraf ochmasdan qatorni bo'ladi |
| `<pre>` | Matnni kodda yozilgandek ko'rsatadi (probel va qatorlar saqlanadi) |

```html
<h2>Birinchi mavzu</h2>
<p>Bu birinchi mavzu haqidagi matn.</p>
<hr>
<h2>Ikkinchi mavzu</h2>
<p>Manzil:<br>Toshkent shahri,<br>Chilonzor tumani</p>
<pre>
  Qor yog'adi
     oppoq
        oppoq
</pre>
```

`<pre>` ichidagi matn odatda monospace shriftda (har bir harf bir xil kenglikda) ko'rsatiladi.

## Nima qilish kerak

1. Sahifangizga bitta `<h1>` sarlavha yozing — sahifaning asosiy mavzusi.
2. Kamida ikkita `<h2>` bo'lim qo'shing, har birining ostida paragraf bo'lsin.
3. Bo'limlar orasiga `<hr>` qo'ying.
4. Bitta paragrafda manzilni `<br>` bilan bir necha qatorga bo'ling.
5. Sarlavhalar tartibini tekshiring: `<h1>` dan keyin `<h2>`, keyin `<h3>` — darajalar sakrab ketmasin.

## O'zingizni tekshiring

```quiz
? Eng muhim (eng katta) sarlavha qaysi?
+ `<h1>`
- `<h6>`
- `<head>`
- `<header>`

? Sahifada nechta `<h1>` bo'lishi tavsiya qilinadi?
+ Bitta
- Kamida uchta
- Har paragrafda bittadan
- Umuman bo'lmasligi kerak

? Kodda paragraf ichida 10 ta probel qo'yilsa, brauzer nechta probel ko'rsatadi?
- 10 ta
+ Bitta
- Hech qancha
- 5 ta

? Yangi paragraf ochmasdan yangi qatorga o'tish uchun nima ishlatiladi?
- `<hr>`
- `<p>`
+ `<br>`
- `<pre>`

? Matnni probel va qatorlari bilan o'z holicha ko'rsatadigan teg qaysi?
- `<p>`
+ `<pre>`
- `<h1>`
- `<hr>`

? Matnni katta qilish uchun `<h1>` ishlatish to'g'rimi?
- Ha, bu eng qulay usul
+ Yo'q, sarlavha faqat sarlavha uchun; o'lcham CSS bilan beriladi
- Faqat `<body>` ichida to'g'ri
- Faqat qalin matn uchun to'g'ri
```

## Topshiriqlar

### 1. Sarlavhalar zinapoyasi · Oson

`<h1>` dan `<h6>` gacha oltita sarlavha yozing. Har birining matni o'z darajasini aytsin: «Bu h1», «Bu h2» va hokazo.

```solution html
<h1>Bu h1</h1>
<h2>Bu h2</h2>
<h3>Bu h3</h3>
<h4>Bu h4</h4>
<h5>Bu h5</h5>
<h6>Bu h6</h6>
```

### 2. Manzil · Oson

Maktabingiz manzilini bitta paragrafda yozing. Har bir qism (shahar, tuman, ko'cha, maktab raqami) yangi qatordan boshlansin.

```solution html
<p>Toshkent shahri<br>Yunusobod tumani<br>Amir Temur ko'chasi, 15-uy<br>45-maktab</p>
```

### 3. Maqola tuzilishi · O'rtacha

«Uy hayvonlari» maqolasini yozing: `h1` sarlavha, ikkita `h2` bo'lim («Mushuklar» va «Itlar»), har birida bittadan paragraf. Bo'limlar orasida `<hr>` bo'lsin.

```solution html
<h1>Uy hayvonlari</h1>
<h2>Mushuklar</h2>
<p>Mushuklar mustaqil va toza hayvonlar.</p>
<hr>
<h2>Itlar</h2>
<p>Itlar sodiq va aqlli do'st.</p>
```

### 4. She'rni saqlash · O'rtacha

Quyidagi she'r `<p>` ichida yozilgani uchun qatorlari va bo'shliqlari yo'qolgan. Uni `<pre>` bilan tuzating, shunda kodda qanday yozilgan bo'lsa, shunday ko'rinsin.

```html
<p>
  Bahor keldi,
     gullar ochildi,
        qushlar sayradi.
</p>
```

```solution html
<pre>
  Bahor keldi,
     gullar ochildi,
        qushlar sayradi.
</pre>
```

### 5. Retsept sahifasi · Qiyin

«Palov» retsepti sahifasini yozing:

* `h1` — taom nomi, `font-size: 48px` bilan;
* `h2` «Masalliqlar» — ostida masalliqlar paragrafda, har biri yangi qatordan (`<br>`);
* `<hr>`;
* `h2` «Tayyorlash» — ostida uchta `h3` bosqich («1-bosqich», «2-bosqich», «3-bosqich»), har birida qisqa paragraf.

```solution html
<h1 style="font-size: 48px;">Palov</h1>
<h2>Masalliqlar</h2>
<p>Guruch — 1 kg<br>Go'sht — 1 kg<br>Sabzi — 1 kg<br>Piyoz — 2 dona<br>Yog' — 200 ml</p>
<hr>
<h2>Tayyorlash</h2>
<h3>1-bosqich</h3>
<p>Yog'ni qizdirib, go'shtni qovuring.</p>
<h3>2-bosqich</h3>
<p>Piyoz va sabzini qo'shib, zirvak tayyorlang.</p>
<h3>3-bosqich</h3>
<p>Guruchni soling, suv qo'shing va damlang.</p>
```
