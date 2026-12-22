---
title: Havolalar
part: html-asoslari
summary: a tegi va href, to'liq va nisbiy manzillar, yangi oynada ochish, sahifa ichidagi havolalar (#id), pochta va telefon havolalari
minutes: 25
---

Internetni «to'r» (web) deyishlariga sabab — **havolalar**. Ular sahifalarni bir-biriga bog'laydi: bir bosish bilan boshqa saytga, o'z saytingizning boshqa sahifasiga yoki shu sahifaning pastki qismiga o'tasiz. HTML'ning to'liq nomi ham *HyperText* — havolali matn degani.

## Qoidalar

1. Havola `<a href="manzil">matn</a>` ko'rinishida yoziladi. `href` bo'lmasa, havola hech qayerga olib bormaydi.
2. Boshqa saytga havola — **to'liq** (absolyut) manzil bilan: `https://` dan boshlanadi.
3. O'z saytingizdagi faylga havola — **nisbiy** manzil bilan: `aloqa.html`, `sahifalar/aloqa.html`, `../index.html`.
4. Havola matni qayerga olib borishini aytsin: «bu yerni bosing» emas, «dars jadvalini ko'rish».
5. Yangi oynada ochiladigan havolaga `target="_blank"` bilan birga `rel="noopener"` ham yoziladi.
6. Sahifa ichidagi joyga havola: `href="#nom"`, maqsad elementida esa `id="nom"`. Bitta `id` sahifada faqat bir marta ishlatiladi.
7. Pochta uchun `mailto:`, telefon uchun `tel:` ishlatiladi; telefon raqami xalqaro ko'rinishda yoziladi: `tel:+998901234567`.
8. Havola ichiga boshqa havola qo'yilmaydi.

## a tegi va href

`<a>` — *anchor* (langar) so'zidan. Ochiluvchi va yopiluvchi teg orasidagi matn bosiladigan bo'ladi, `href` esa qayerga borishni aytadi:

```html
<p>Bilimlarni <a href="https://uz.wikipedia.org">O'zbekcha Vikipediya</a>dan izlang.</p>
<p>Dasturlash bo'yicha qo'llanma: <a href="https://developer.mozilla.org" title="Mozilla dasturchilar tarmog'i">MDN</a></p>
```

* `href="https://uz.wikipedia.org"` — havola manzili;
* `title="..."` — sichqoncha havola ustida turganda chiqadigan qo'shimcha izoh (majburiy emas). «MDN» ustiga sichqonchani olib boring.

Brauzer havolalarni odatda ko'k rangda va tagiga chizilgan holda ko'rsatadi, ochilganlarini esa binafsha rangda. Ko'rinishini keyinroq CSS bilan o'zgartiramiz.

## To'liq va nisbiy manzillar

**To'liq** manzil saytning internetdagi aniq joyini ko'rsatadi: `https://kun.uz/news`. U boshqa saytlarga havola qilish uchun kerak.

**Nisbiy** manzil esa joriy faylga nisbatan yo'lni ko'rsatadi. Masalan, saytingiz papkasi shunday tuzilgan bo'lsin:

```text
mening-saytim/
├── index.html
├── aloqa.html
└── sahifalar/
    ├── hobbilar.html
    └── galereya.html
```

| Qaysi fayldan | Qaysi faylga | href |
|---|---|---|
| `index.html` | `aloqa.html` | `aloqa.html` — shu papkada |
| `index.html` | `hobbilar.html` | `sahifalar/hobbilar.html` — ichki papkaga kirib |
| `sahifalar/hobbilar.html` | `galereya.html` | `galereya.html` — ikkalasi bir papkada |
| `sahifalar/hobbilar.html` | `index.html` | `../index.html` — `..` bir papka yuqoriga chiqadi |

```html
<p>
  <a href="index.html">Bosh sahifa</a> |
  <a href="aloqa.html">Aloqa</a> |
  <a href="sahifalar/hobbilar.html">Hobbilarim</a>
</p>
```

Bu havolalarni bosing: natija oynasida bu fayllar yo'q, shuning uchun pastda izoh chiqadi. O'z kompyuteringizda esa fayllar mavjud bo'lsa, ular ochiladi.

!!! tip "Nima uchun nisbiy manzil?"
    Saytingizni boshqa kompyuterga yoki internetga ko'chirsangiz ham, nisbiy havolalar ishlayveradi: ular fayllarning bir-biriga nisbatan joyiga bog'langan, aniq diskka (`C:\Users\...`) emas.

## Yangi oynada ochish

Odatda havola joriy oynaning o'rnida ochiladi. Boshqa saytga olib boradigan havolani **yangi oynada** (yangi yorliqda) ochish uchun `target="_blank"` yoziladi. Unga doim `rel="noopener"` qo'shing: u ochilgan sayt sizning sahifangizni boshqara olmasligini ta'minlaydi.

```html
<p>
  <a href="https://www.wikipedia.org" target="_blank" rel="noopener">Vikipediya (yangi oynada)</a>
</p>
```

## Sahifa ichidagi havolalar

Uzun sahifada kerakli joyga tez o'tish uchun **mundarija** qilinadi. Maqsadli elementga `id` beriladi, havolada esa `#` dan keyin shu `id` yoziladi:

```html
<h1 id="tepa">Fasllar</h1>
<p>
  <a href="#bahor">Bahor</a> ·
  <a href="#yoz">Yoz</a> ·
  <a href="#kuz">Kuz</a>
</p>

<h2 id="bahor">Bahor</h2>
<p>Bahorda daraxtlar gullaydi, qushlar issiq o'lkalardan qaytadi. Kunlar uzayib, havo iliqlashadi.</p>
<p>Navro'z bayrami ham bahorda — 21-martda nishonlanadi.</p>

<h2 id="yoz">Yoz</h2>
<p>Yozda kunlar eng uzun bo'ladi. Maktab ta'tilga chiqadi, mevalar pishadi.</p>
<p>Yoz — suzish, sayohat va dam olish fasli.</p>

<h2 id="kuz">Kuz</h2>
<p>Kuzda barglar sarg'ayib to'kiladi, paxta terimi boshlanadi.</p>
<p><a href="#tepa">↑ Yuqoriga qaytish</a></p>
```

* `id="bahor"` — elementning sahifadagi yagona nomi;
* `href="#bahor"` — «shu sahifadagi `bahor` nomli elementga o'tish»;
* boshqa sahifaning ma'lum joyiga ham havola qilsa bo'ladi: `aloqa.html#manzil`.

## Pochta va telefon havolalari

```html
<p>Savollar bo'lsa, yozing: <a href="mailto:maktab@example.uz">maktab@example.uz</a></p>
<p>Qo'ng'iroq qiling: <a href="tel:+998712345678">+998 71 234 56 78</a></p>
```

* `mailto:` — bosilganda pochta dasturi yangi xat oynasi bilan ochiladi;
* `tel:` — telefonda bosilganda shu raqamga qo'ng'iroq qilish taklif qilinadi.

## Nima qilish kerak

1. `mening-saytim` papkasida `index.html` va `aloqa.html` fayllari bo'lsin (ikkalasida to'liq skelet).
2. `index.html` ga `aloqa.html` ga olib boradigan havola, `aloqa.html` ga esa `index.html` ga qaytadigan havola qo'shing. Ikkalasini ham bosib tekshiring.
3. `sahifalar` papkasini yarating, ichida `hobbilar.html`. Unga `index.html` dan havola qiling (`sahifalar/hobbilar.html`), undan bosh sahifaga esa `../index.html` orqali qayting.
4. `index.html` ga bitta tashqi saytga havola qo'shing: yangi oynada ochilsin (`target="_blank" rel="noopener"`).
5. `aloqa.html` ga pochta (`mailto:`) va telefon (`tel:`) havolalarini qo'shing.
6. Biror havolani ataylab xato yozing (masalan, `alaqa.html`) va bosing: brauzer «fayl topilmadi» deydi. So'ng tuzating.

## O'zingizni tekshiring

```quiz
? Havola qayerga olib borishini qaysi atribut belgilaydi?
- `src`
+ `href`
- `link`
- `target`

? `sahifalar/hobbilar.html` faylidan bosh sahifadagi `index.html` ga to'g'ri havola qaysi?
- `index.html`
- `sahifalar/index.html`
+ `../index.html`
- `/sahifalar/../../index.html`
> `..` — bir papka yuqoriga chiqish. `hobbilar.html` `sahifalar` papkasida, `index.html` esa undan bir pog'ona yuqorida.

? Havola yangi oynada ochilishi uchun nima yoziladi?
- `new="window"`
+ `target="_blank"`
- `href="_blank"`
- `open="new"`
> Bilan birga `rel="noopener"` ham yozish odat.

? `<a href="#yoz">` bosilganda nima bo'ladi?
- `yoz.html` fayli ochiladi
+ Shu sahifadagi `id="yoz"` elementiga o'tiladi
- Qidiruv tizimida «yoz» so'zi qidiriladi
- Hech narsa
> `#` — sahifa ichidagi joy.

? Telefon raqamiga havola qaysi?
- `<a href="phone:998712345678">`
+ `<a href="tel:+998712345678">`
- `<a tel="+998712345678">`
- `<a href="call://+998712345678">`

? Qaysi havola matni eng yaxshi?
- `Bu yerni bosing`
- `Havola`
+ `Dars jadvalini yuklab olish`
- `https://maktab.uz/jadval.pdf`
> Havola matni qayerga olib borishini aniq aytishi kerak.
```

## Topshiriqlar

### 1. Ensiklopediya · Oson

Vikipediyaning «Kompyuter» maqolasiga (`https://uz.wikipedia.org/wiki/Kompyuter`) havola qiling. Havola yangi oynada ochilsin va ustiga sichqoncha borganda «Vikipediya maqolasi» degan izoh chiqsin.

```solution html
<p>Kompyuter haqida batafsil:
  <a href="https://uz.wikipedia.org/wiki/Kompyuter" target="_blank" rel="noopener" title="Vikipediya maqolasi">Kompyuter — Vikipediya</a>
</p>
```

### 2. Aloqa ma'lumotlari · Oson

«Biz bilan bog'laning» sarlavhali qism yozing: pochta manzili va telefon raqami bosiladigan havola bo'lsin.

```solution html
<h2>Biz bilan bog'laning</h2>
<p>Pochta: <a href="mailto:info@maktab15.uz">info@maktab15.uz</a></p>
<p>Telefon: <a href="tel:+998901112233">+998 90 111 22 33</a></p>
```

### 3. Yo'lni toping · O'rtacha

Sayt papkasi shunday:

```text
sayt/
├── index.html
├── yangiliklar/
│   ├── sport.html
│   └── fan.html
└── haqida/
    └── jamoa.html
```

`yangiliklar/sport.html` sahifasi uchun menyu yozing: bosh sahifaga, «Fan yangiliklari» (`fan.html`) ga va «Jamoamiz» (`jamoa.html`) sahifasiga to'g'ri nisbiy havolalar bo'lsin.

```solution html
<!-- Bu fayl: sayt/yangiliklar/sport.html -->
<p>
  <a href="../index.html">Bosh sahifa</a> |
  <a href="fan.html">Fan yangiliklari</a> |
  <a href="../haqida/jamoa.html">Jamoamiz</a>
</p>
```

### 4. Mundarija · O'rtacha

«Mening maktabim» sahifasini yozing: tepada uchta bo'limga havolali mundarija («Tarixi», «O'qituvchilar», «To'garaklar»), pastda shu uchta bo'lim (`<h2>` va bittadan paragraf). Har bir bo'lim oxirida «↑ Yuqoriga» havolasi mundarijaga qaytarsin.

```solution html
<h1>Mening maktabim</h1>
<p id="mundarija">
  <a href="#tarixi">Tarixi</a> ·
  <a href="#oqituvchilar">O'qituvchilar</a> ·
  <a href="#togaraklar">To'garaklar</a>
</p>

<h2 id="tarixi">Tarixi</h2>
<p>Maktabimiz 1965-yilda ochilgan va shu yil 61 yoshga to'ldi.</p>
<p><a href="#mundarija">↑ Yuqoriga</a></p>

<h2 id="oqituvchilar">O'qituvchilar</h2>
<p>Maktabimizda 48 nafar tajribali o'qituvchi ishlaydi.</p>
<p><a href="#mundarija">↑ Yuqoriga</a></p>

<h2 id="togaraklar">To'garaklar</h2>
<p>Shaxmat, robototexnika, rasm va futbol to'garaklari bor.</p>
<p><a href="#mundarija">↑ Yuqoriga</a></p>
```

### 5. Sinf sahifasi · Qiyin

O'z sinfingiz uchun bitta sahifa yarating (to'liq skelet bilan). Unda:

* tepada menyu: `index.html`, `jadval.html` va `sahifalar/galereya.html` ga nisbiy havolalar;
* mundarija: «O'quvchilar», «Foydali saytlar», «Aloqa» bo'limlariga;
* «Foydali saytlar» bo'limida kamida ikkita tashqi sayt — yangi oynada, xavfsiz (`rel="noopener"`), har biriga `title` izohi bilan;
* «Aloqa» bo'limida sinf rahbarining pochtasi (`mailto:`) va telefoni (`tel:`);
* sahifa oxirida mundarijaga qaytaruvchi havola.

```solution html
<!DOCTYPE html>
<html lang="uz">
  <head>
    <meta charset="UTF-8">
    <title>7-A sinf</title>
  </head>
  <body>
    <p>
      <a href="index.html">Bosh sahifa</a> |
      <a href="jadval.html">Dars jadvali</a> |
      <a href="sahifalar/galereya.html">Galereya</a>
    </p>

    <h1 id="tepa">7-A sinf sahifasi</h1>
    <p>
      <a href="#oquvchilar">O'quvchilar</a> ·
      <a href="#saytlar">Foydali saytlar</a> ·
      <a href="#aloqa">Aloqa</a>
    </p>

    <h2 id="oquvchilar">O'quvchilar</h2>
    <p>Sinfimizda 28 nafar o'quvchi bor: 15 qiz va 13 o'g'il bola.</p>

    <h2 id="saytlar">Foydali saytlar</h2>
    <p><a href="https://uz.wikipedia.org" target="_blank" rel="noopener" title="Erkin ensiklopediya">Vikipediya</a></p>
    <p><a href="https://developer.mozilla.org" target="_blank" rel="noopener" title="HTML va CSS qo'llanmasi">MDN Web Docs</a></p>

    <h2 id="aloqa">Aloqa</h2>
    <p>Sinf rahbari: Malika Rahimova</p>
    <p>Pochta: <a href="mailto:malika.rahimova@example.uz">malika.rahimova@example.uz</a></p>
    <p>Telefon: <a href="tel:+998935556677">+998 93 555 66 77</a></p>

    <p><a href="#tepa">↑ Sahifa boshiga</a></p>
  </body>
</html>
```
