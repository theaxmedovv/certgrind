---
title: Jadvallar
part: kontent
summary: table, tr, th, td; chegaralar va border-collapse; o'lcham; ustun va qator sarlavhalari, caption; padding va border-spacing; colspan va rowspan; zebra va hover uslublari; colgroup
minutes: 35
w3s: html_tables html_table_borders html_table_sizes html_table_headers html_table_padding_spacing html_table_colspan_rowspan html_table_styling html_table_colgroup
---

Jadval ma'lumotni qator va ustunlarga joylaydi: dars jadvali, baholar, narxlar. HTML jadvali `<table>` tegi bilan yoziladi.

## Qoidalar

1. Jadval `<table>`, qator `<tr>`, katak `<td>`, sarlavha katagi `<th>` bilan yoziladi.
2. Jadval qatorma-qator yoziladi: har bir `<tr>` ichida shu qatorning kataklari.
3. `<th>` matni odatda qalin va markazda ko'rinadi. U ustun yoki qator sarlavhasi uchun.
4. Chegara CSS `border` bilan beriladi. Qo'sh chiziq bo'lmasligi uchun `border-collapse: collapse` yoziladi.
5. Katakni bir nechta ustunga cho'zish — `colspan`, bir nechta qatorga — `rowspan`.
6. Jadvalni sahifa joylashuvi (menyu, ustunlar) uchun ishlatmang — faqat jadval ma'lumoti uchun. Joylashuv uchun CSS bor.

## Jadval tuzilishi

```html
<table>
  <tr>
    <th>Ism</th>
    <th>Fan</th>
    <th>Baho</th>
  </tr>
  <tr>
    <td>Aziza</td>
    <td>Matematika</td>
    <td>5</td>
  </tr>
  <tr>
    <td>Bobur</td>
    <td>Fizika</td>
    <td>4</td>
  </tr>
</table>
```

* `<table>` — jadval;
* `<tr>` (table row) — qator;
* `<th>` (table header) — sarlavha katagi;
* `<td>` (table data) — oddiy katak. Uning ichida matn, rasm, ro'yxat va hatto boshqa jadval bo'lishi mumkin.

## Chegaralar

Jadvalda chegara odatda yo'q. Uni CSS bilan qo'shamiz:

```html
<style>
  table, th, td {
    border: 1px solid black;
  }
</style>
<table>
  <tr><th>Kun</th><th>Fan</th></tr>
  <tr><td>Dushanba</td><td>Matematika</td></tr>
</table>
```

Har bir katak va jadvalning o'z chegarasi bo'lgani uchun qo'sh chiziq chiqdi. Uni bitta qilish:

```html
<style>
  table, th, td {
    border: 1px solid black;
    border-collapse: collapse;
  }
  th { background-color: #96d4d4; }
</style>
<table>
  <tr><th>Kun</th><th>Fan</th></tr>
  <tr><td>Dushanba</td><td>Matematika</td></tr>
  <tr><td>Seshanba</td><td>Ona tili</td></tr>
</table>
```

Chegara turi `border-style` bilan o'zgaradi: `solid` (to'g'ri), `dotted` (nuqtali), `dashed` (shtrixli), `double` (qo'sh), `none` (yo'q). Chegara rangini katak foni bilan bir xil qilsangiz, chegara ko'rinmaydi, lekin kataklar ajralib turadi.

## O'lchamlar

Jadval, ustun va qator o'lchami `width` va `height` bilan beriladi:

```html
<style>
  table, th, td { border: 1px solid gray; border-collapse: collapse; }
</style>
<table style="width: 100%;">
  <tr style="height: 50px;">
    <th style="width: 60%;">Kitob</th>
    <th>Muallif</th>
  </tr>
  <tr><td>O'tkan kunlar</td><td>Abdulla Qodiriy</td></tr>
  <tr><td>Kecha va kunduz</td><td>Cho'lpon</td></tr>
</table>
```

* `width: 100%` — jadval butun kenglikni egallaydi;
* `th` dagi `width: 60%` — butun ustun shu kenglikda bo'ladi;
* `tr` dagi `height: 50px` — qator balandligi.

## Sarlavhalar va caption

`<th>` faqat birinchi qatorda emas, birinchi ustunda ham bo'lishi mumkin — u holda har bir qatorning sarlavhasi bo'ladi. `<caption>` jadval nomini yozadi va `<table>` dan keyin birinchi turadi:

```html
<style>
  table, th, td { border: 1px solid gray; border-collapse: collapse; }
  th { text-align: left; }
</style>
<table>
  <caption>Oylik xarajatlar</caption>
  <tr><th>Oy</th><td>Yanvar</td><td>Fevral</td></tr>
  <tr><th>Summa</th><td>500 000</td><td>420 000</td></tr>
</table>
```

* bu yerda sarlavhalar chap ustunda;
* `th { text-align: left; }` — sarlavhalarni chapga tekislaydi (odatda markazda bo'ladi).

## Padding va border-spacing

`padding` — katak matni va chegarasi orasidagi bo'shliq. `border-spacing` — kataklar orasidagi bo'shliq (`border-collapse` bo'lmaganda ishlaydi):

```html
<style>
  .birinchi, .birinchi th, .birinchi td { border: 1px solid gray; border-collapse: collapse; }
  .birinchi th, .birinchi td { padding: 12px; }
  .ikkinchi { border-spacing: 10px; }
  .ikkinchi td { border: 1px solid gray; padding: 6px; }
</style>
<table class="birinchi">
  <tr><th>Padding</th><td>12px</td></tr>
</table>
<br>
<table class="ikkinchi">
  <tr><td>Kataklar</td><td>orasida</td><td>10px</td></tr>
</table>
```

Padding tomonlar bo'yicha ham beriladi: `padding-top`, `padding-bottom`, `padding-left`, `padding-right`.

## colspan va rowspan

`colspan="2"` — katak 2 ta ustunni egallaydi; `rowspan="2"` — katak 2 ta qatorni egallaydi:

```html
<style>
  table, th, td { border: 1px solid gray; border-collapse: collapse; padding: 6px; }
</style>
<table>
  <tr><th colspan="2">Ism</th><th>Yosh</th></tr>
  <tr><td>Aziza</td><td>Karimova</td><td>13</td></tr>
</table>
<br>
<table>
  <tr><th>Ism</th><td>Bobur</td></tr>
  <tr><th rowspan="2">Telefon</th><td>+998 90 000 00 01</td></tr>
  <tr><td>+998 90 000 00 02</td></tr>
</table>
```

* birinchi jadvalda «Ism» ikki ustunni egallagan — ism va familiya ustida;
* ikkinchi jadvalda «Telefon» ikki qatorni egallagan. Uchinchi qatorda shu sababli faqat bitta `<td>` yozilgan.

## Jadvalga uslub berish

Zebra chiziqlar — har ikkinchi qatorga fon. `:nth-child(even)` — juft qatorlar, `:hover` — sichqoncha ustidagi qator:

```html
<style>
  table { width: 100%; border-collapse: collapse; }
  th, td { padding: 8px; text-align: left; border-bottom: 1px solid #ddd; }
  th { background-color: #04aa6d; color: white; }
  tr:nth-child(even) { background-color: #f2f2f2; }
  tr:hover { background-color: #d1fae5; }
</style>
<table>
  <tr><th>Mahsulot</th><th>Narx</th></tr>
  <tr><td>Non</td><td>4 000</td></tr>
  <tr><td>Sut</td><td>12 000</td></tr>
  <tr><td>Tuxum</td><td>18 000</td></tr>
  <tr><td>Olma</td><td>15 000</td></tr>
</table>
```

* `border-bottom` — faqat pastki chiziq: gorizontal ajratgichlar;
* `tr:nth-child(even)` — juft qatorlar kulrang (`odd` — toq qatorlar);
* `tr:hover` — sichqoncha turgan qator och yashil.

## colgroup: ustunlarga uslub

`<colgroup>` va `<col>` butun ustunga uslub beradi. `<colgroup>` `<caption>` dan keyin, birinchi `<tr>` dan oldin yoziladi. `span` — nechta ustunga ta'sir qilishi:

```html
<style>
  table, th, td { border: 1px solid gray; border-collapse: collapse; padding: 6px; }
</style>
<table>
  <colgroup>
    <col span="2" style="background-color: #fde68a;">
    <col style="background-color: #bfdbfe;">
  </colgroup>
  <tr><th>Du</th><th>Se</th><th>Chor</th></tr>
  <tr><td>1</td><td>2</td><td>3</td></tr>
  <tr><td>8</td><td>9</td><td>10</td></tr>
</table>
```

`<col>` ga faqat bir nechta xususiyat ishlaydi: `width`, `background`, `border`, `visibility`. Ustunni yashirish uchun `visibility: collapse` ishlatiladi.

## Nima qilish kerak

1. Sinfingizning bir haftalik dars jadvalini HTML jadval qilib yozing: ustunlar — kunlar, qatorlar — dars soatlari.
2. Birinchi qatorni `<th>` bilan yozing va jadvalga `<caption>` qo'shing.
3. CSS bilan chegara bering va `border-collapse: collapse` qo'shing.
4. Kataklarga `padding` va zebra chiziqlar bering.
5. Tanaffus qatorini `colspan` bilan butun jadval kengligiga cho'zing.

## O'zingizni tekshiring

```quiz
? Jadvalda qator qaysi teg bilan yoziladi?
- `<td>`
+ `<tr>`
- `<th>`
- `<row>`

? Bu jadvalda nechta ustun bor?
| <table>
|   <tr><th colspan="2">Ism</th><th>Yosh</th></tr>
|   <tr><td>Aziza</td><td>Karimova</td><td>13</td></tr>
| </table>
- 2
+ 3
- 4
- 5
> «Ism» katagi `colspan="2"` bilan ikki ustunni egallaydi, «Yosh» — uchinchi ustun.

? Qo'sh chegara chiziqlarini bitta qilish uchun?
+ `border-collapse: collapse;`
- `border-spacing: 0;`
- `border: single;`
- `border-style: one;`

? Katak 3 ta ustunni egallashi uchun?
- `rowspan="3"`
+ `colspan="3"`
- `width="3"`
- `span="3"`

? Jadval nomini yozadigan teg?
- `<title>`
- `<th>`
+ `<caption>`
- `<legend>`

? Juft qatorlarga fon berish selektori qaysi?
- `tr:hover`
+ `tr:nth-child(even)`
- `tr:odd`
- `tr:nth-child(odd)`
```

## Topshiriqlar

### 1. Oddiy jadval · Oson

Uch qator va ikki ustunli jadval yozing: «Shahar» va «Aholisi». Birinchi qator sarlavha (`th`), chegarasi 1px qora, `border-collapse: collapse`.

```solution html
<style>
  table, th, td { border: 1px solid black; border-collapse: collapse; }
</style>
<table>
  <tr><th>Shahar</th><th>Aholisi</th></tr>
  <tr><td>Toshkent</td><td>3 mln</td></tr>
  <tr><td>Samarqand</td><td>600 ming</td></tr>
</table>
```

### 2. Caption va padding · Oson

Oldingi jadvalga `<caption>` «O'zbekiston shaharlari» qo'shing, kataklarga 10px padding bering, sarlavhalarni chapga tekislang.

```solution html
<style>
  table, th, td { border: 1px solid black; border-collapse: collapse; }
  th, td { padding: 10px; }
  th { text-align: left; }
</style>
<table>
  <caption>O'zbekiston shaharlari</caption>
  <tr><th>Shahar</th><th>Aholisi</th></tr>
  <tr><td>Toshkent</td><td>3 mln</td></tr>
  <tr><td>Samarqand</td><td>600 ming</td></tr>
</table>
```

### 3. Birlashgan kataklar · O'rtacha

Jadval yozing: birinchi qatorda «7-A sinf» sarlavhasi uchta ustunni egallasin (`colspan`). Ikkinchi qator: «Ism», «Fan», «Baho». Keyin «Aziza» ismi ikki qatorni egallasin (`rowspan`): uning ikkita fani va bahosi.

```solution html
<style>
  table, th, td { border: 1px solid gray; border-collapse: collapse; padding: 6px; }
</style>
<table>
  <tr><th colspan="3">7-A sinf</th></tr>
  <tr><th>Ism</th><th>Fan</th><th>Baho</th></tr>
  <tr><td rowspan="2">Aziza</td><td>Matematika</td><td>5</td></tr>
  <tr><td>Fizika</td><td>4</td></tr>
</table>
```

### 4. Zebra jadval · O'rtacha

Narxlar jadvali yozing (kamida 5 qator): jadval kengligi 100%; sarlavha foni `#1e40af`, matni oq; juft qatorlar foni `#eff6ff`; sichqoncha ustidagi qator foni `#bfdbfe`; faqat pastki chegaralar (`border-bottom: 1px solid #ddd`).

```solution html
<style>
  table { width: 100%; border-collapse: collapse; }
  th, td { padding: 8px; text-align: left; border-bottom: 1px solid #ddd; }
  th { background-color: #1e40af; color: white; }
  tr:nth-child(even) { background-color: #eff6ff; }
  tr:hover { background-color: #bfdbfe; }
</style>
<table>
  <tr><th>Kitob</th><th>Narx</th></tr>
  <tr><td>Daftar</td><td>5 000</td></tr>
  <tr><td>Ruchka</td><td>2 000</td></tr>
  <tr><td>Chizg'ich</td><td>3 000</td></tr>
  <tr><td>Kalkulyator</td><td>45 000</td></tr>
  <tr><td>Ryukzak</td><td>150 000</td></tr>
</table>
```

### 5. Dars jadvali · Qiyin

Uch kunlik dars jadvalini yozing:

* `<caption>` «7-A dars jadvali»;
* ustunlar: «Soat», «Dushanba», «Seshanba», «Chorshanba»;
* 3 ta dars qatori, ikkinchi va uchinchi dars orasida «Tanaffus» qatori — u butun jadval kengligida (`colspan="4"`), markazda, foni `#fef3c7`;
* «Soat» ustuni `<colgroup>` bilan kulrang fonda (`#e5e7eb`);
* chegaralar bitta chiziq, kataklarda padding 8px.

```solution html
<style>
  table, th, td { border: 1px solid #9ca3af; border-collapse: collapse; }
  th, td { padding: 8px; }
  .tanaffus { text-align: center; background-color: #fef3c7; }
</style>
<table>
  <caption>7-A dars jadvali</caption>
  <colgroup>
    <col style="background-color: #e5e7eb;">
    <col span="3">
  </colgroup>
  <tr><th>Soat</th><th>Dushanba</th><th>Seshanba</th><th>Chorshanba</th></tr>
  <tr><td>8:30</td><td>Matematika</td><td>Ona tili</td><td>Fizika</td></tr>
  <tr><td>9:20</td><td>Ingliz tili</td><td>Tarix</td><td>Informatika</td></tr>
  <tr><td colspan="4" class="tanaffus">Tanaffus</td></tr>
  <tr><td>10:30</td><td>Biologiya</td><td>Matematika</td><td>Jismoniy tarbiya</td></tr>
</table>
```
