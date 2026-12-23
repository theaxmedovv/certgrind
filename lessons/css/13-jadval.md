---
title: CSS jadvallar — chegara, o'lcham, tekislash, bezak va moslashuvchan jadval
part: matn
summary: Jadval chegaralari va border-collapse; width va height; text-align va vertical-align kataklarda; padding; gorizontal chiziqlar; hover qator; navbatma-navbat rangli qatorlar (zebra); sarlavha rangi; keng jadvalni overflow-x bilan aylantiriladigan qilish
minutes: 25
w3s: css_table css_table_size css_table_align css_table_style css_table_responsive
---

HTML'da yozilgan jadval brauzerda juda oddiy ko'rinadi: chegarasiz, kataklar bir-biriga yopishgan. CSS bilan uni o'qishga qulay qilish mumkin: chiziqlar, ichki masofa, sarlavha rangi, navbatma-navbat bo'yalgan qatorlar.

## Qoidalar

1. Chegara `table`, `th` va `td` ga alohida beriladi: `table, th, td { border: 1px solid; }`.
2. Standart holatda har katakning o'z chegarasi bor — chiziqlar qo'sh chiqadi. `border-collapse: collapse` ularni bitta chiziqqa birlashtiradi.
3. `width` va `height` jadvalga ham, `th`/`td` ga ham beriladi. `width: 100%` — jadval butun kenglikni egallaydi.
4. Katakdagi matn: `text-align` — gorizontal (`th` standartda markazda, `td` chapda), `vertical-align` — vertikal (`top`, `middle`, `bottom`).
5. Kataklarga `padding` berib, matn va chiziq orasida joy qoldiring.
6. `tr:nth-child(even)` — juft qatorlar (zebra uchun), `tr:hover` — sichqoncha ustidagi qator.
7. Keng jadvalni `overflow-x: auto` li div ichiga qo'ying — tor ekranda jadval yonga aylantiriladi, sahifa buzilmaydi.

## Chegaralar

```html
<style>
  .t1, .t1 th, .t1 td { border: 1px solid #334155; }
  .t2 { border-collapse: collapse; margin-top: 10px; }
  .t2, .t2 th, .t2 td { border: 1px solid #334155; }
  .t3 { border-collapse: collapse; margin-top: 10px; border: 2px solid #2563eb; }
</style>
<table class="t1">
  <tr><th>Ism</th><th>Ball</th></tr>
  <tr><td>Ali</td><td>87</td></tr>
</table>
<table class="t2">
  <tr><th>Ism</th><th>Ball</th></tr>
  <tr><td>Ali</td><td>87</td></tr>
</table>
<table class="t3">
  <tr><th>Ism</th><th>Ball</th></tr>
  <tr><td>Ali</td><td>87</td></tr>
</table>
```

* birinchi jadvalda chiziqlar qo'sh: jadvalning o'z chegarasi va har katakning chegarasi alohida;
* ikkinchisida `border-collapse: collapse` — bitta chiziq;
* uchinchisida chegara faqat `table` ga berilgan — faqat tashqi ramka chiqdi.

## O'lcham va tekislash

```html
<style>
  table { border-collapse: collapse; width: 100%; }
  th, td { border: 1px solid #94a3b8; }
  th { height: 40px; background: #e2e8f0; }
  .chap { text-align: left; }
  .ong { text-align: right; }
  .baland td { height: 60px; }
</style>
<table>
  <tr><th class="chap">Mahsulot</th><th style="width: 30%;">Narx</th></tr>
  <tr><td>Daftar</td><td class="ong">5 000</td></tr>
  <tr class="baland"><td style="vertical-align: top;">vertical-align: top</td><td class="ong" style="vertical-align: bottom;">bottom</td></tr>
</table>
```

* `width: 100%` — jadval ota-element kengligini to'liq egalladi, «Narx» ustuni esa 30%;
* sonlar o'ngga tekislandi — xonalari bir-birining ostida turadi, solishtirish oson;
* `vertical-align` standartda `middle` — balandroq qatorda matnni tepaga yoki pastga surish mumkin.

## Jadvalni bezash

```html
<style>
  .chiroyli { border-collapse: collapse; width: 100%; font-family: Arial; font-size: 15px; }
  .chiroyli th, .chiroyli td { padding: 10px 12px; text-align: left; border-bottom: 1px solid #e2e8f0; }
  .chiroyli th { background: #0f766e; color: white; }
  .chiroyli tr:nth-child(even) { background: #f0fdfa; }
  .chiroyli tr:hover { background: #ccfbf1; }
</style>
<table class="chiroyli">
  <tr><th>O'quvchi</th><th>Sinf</th><th>Ball</th></tr>
  <tr><td>Aziza Karimova</td><td>7-A</td><td>95</td></tr>
  <tr><td>Bobur Aliyev</td><td>7-A</td><td>88</td></tr>
  <tr><td>Dilnoza Rasulova</td><td>7-B</td><td>91</td></tr>
  <tr><td>Jasur Toshmatov</td><td>7-B</td><td>79</td></tr>
</table>
```

* `padding` — kataklar «nafas oladi», matn chiziqlarga yopishmaydi;
* faqat `border-bottom` — vertikal chiziqlarsiz, zamonaviy ko'rinish;
* `tr:nth-child(even)` — 2-, 4-, 6-qatorlar och yashil (zebra). Sarlavha qatori ham birinchi `tr` hisoblanadi;
* `tr:hover` — sichqoncha turgan qator ajralib turadi, uzun qatorni ko'z bilan kuzatish oson.

## Moslashuvchan jadval

Natija oynasini torroq qilib ko'ring:

```html
<style>
  .oralgich { overflow-x: auto; border: 1px solid #cbd5e1; }
  .keng { border-collapse: collapse; min-width: 700px; }
  .keng th, .keng td { border: 1px solid #cbd5e1; padding: 8px; white-space: nowrap; }
  .keng th { background: #f1f5f9; }
</style>
<div class="oralgich">
  <table class="keng">
    <tr><th>Ism</th><th>Dushanba</th><th>Seshanba</th><th>Chorshanba</th><th>Payshanba</th><th>Juma</th><th>Shanba</th></tr>
    <tr><td>Aziza</td><td>5</td><td>4</td><td>5</td><td>5</td><td>4</td><td>5</td></tr>
    <tr><td>Bobur</td><td>4</td><td>4</td><td>3</td><td>5</td><td>5</td><td>4</td></tr>
  </table>
</div>
```

* jadval 700px dan torroq bo'lmaydi; oyna tor bo'lsa, div ichida gorizontal aylantirish paydo bo'ladi;
* sahifaning qolgan qismi siqilmaydi va yonga chiqib ketmaydi.

## Nima qilish kerak

1. Har jadvalda `border-collapse: collapse` va kataklarga `padding` dan boshlang.
2. Sarlavha qatorini fon rangi bilan ajrating, sonli ustunlarni o'ngga tekislang.
3. Ko'p qatorli jadvallarga zebra (`nth-child(even)`) va `tr:hover` qo'shing.
4. Ustunlari ko'p jadvalni `overflow-x: auto` li div ichiga qo'ying va telefonda tekshiring.
5. Jadvalni sahifa maketi uchun ishlatmang — u faqat jadval ko'rinishidagi ma'lumot uchun.

## O'zingizni tekshiring

```quiz
? Jadvaldagi qo'sh chiziqlarni bitta qilish uchun?
- `border-spacing: 0;`
+ `border-collapse: collapse;`
- `border: single;`
- `border-style: collapse;`

? `th` dagi matn standartda qanday tekislanadi?
- Chapga
+ Markazga
- O'ngga
- Ikki chetga

? Juft qatorlarni bo'yash uchun qaysi selektor?
- `tr:even`
+ `tr:nth-child(even)`
- `tr:hover`
- `tr:first-child`

? Katak ichidagi matnni tepaga surish uchun?
- `text-align: top;`
+ `vertical-align: top;`
- `align-items: top;`
- `padding-top: 0;`

? Tor ekranda keng jadval sahifani buzmasligi uchun?
- Jadvalga `width: 100px` berish
+ Jadvalni `overflow-x: auto` li div ichiga qo'yish
- `border-collapse: collapse` berish
- Kataklarni `display: none` qilish
```

## Topshiriqlar

### 1. Oddiy chiziqli jadval · Oson

3 ustunli (Fan, O'qituvchi, Xona) va 3 qatorli jadval yozing. Chiziqlar bitta, 1px qora, kataklarda 8px padding.

```solution html
<style>
  table { border-collapse: collapse; }
  th, td { border: 1px solid black; padding: 8px; }
</style>
<table>
  <tr><th>Fan</th><th>O'qituvchi</th><th>Xona</th></tr>
  <tr><td>Matematika</td><td>Karimova M.</td><td>204</td></tr>
  <tr><td>Fizika</td><td>Aliyev B.</td><td>310</td></tr>
  <tr><td>Informatika</td><td>Rasulov J.</td><td>115</td></tr>
</table>
```

### 2. Butun kenglikdagi narxlar · Oson

Mahsulot va narx ustunli jadval yozing: jadval 100% kenglikda, narx ustuni 120px va o'ngga tekislangan, sarlavha foni `#e0e7ff`.

```solution html
<style>
  table { width: 100%; border-collapse: collapse; }
  th, td { border: 1px solid #a5b4fc; padding: 8px; }
  th { background: #e0e7ff; }
  .narx { width: 120px; text-align: right; }
</style>
<table>
  <tr><th>Mahsulot</th><th class="narx">Narx</th></tr>
  <tr><td>Ruchka</td><td class="narx">2 000</td></tr>
  <tr><td>Daftar</td><td class="narx">5 000</td></tr>
</table>
```

### 3. Zebra jadval · O'rtacha

Kamida 5 qatorli o'quvchilar jadvali yozing: sarlavha foni `#1e40af` va oq matn, juft qatorlar `#eff6ff`, hover'da `#bfdbfe`, faqat gorizontal chiziqlar.

```solution html
<style>
  table { border-collapse: collapse; width: 100%; font-family: Arial; }
  th, td { padding: 8px 10px; text-align: left; border-bottom: 1px solid #cbd5e1; }
  th { background: #1e40af; color: white; }
  tr:nth-child(even) { background: #eff6ff; }
  tr:hover { background: #bfdbfe; }
</style>
<table>
  <tr><th>Ism</th><th>Ball</th></tr>
  <tr><td>Aziza</td><td>95</td></tr>
  <tr><td>Bobur</td><td>88</td></tr>
  <tr><td>Dilnoza</td><td>91</td></tr>
  <tr><td>Jasur</td><td>79</td></tr>
  <tr><td>Malika</td><td>84</td></tr>
</table>
```

### 4. Dars jadvali · O'rtacha

Dars jadvali yozing: birinchi ustun (soatlar) kulrang fonli va qalin, kataklar balandligi 50px, matn katak markazida (ham gorizontal, ham vertikal), chiziqlar 1px `#94a3b8`.

```solution html
<style>
  table { border-collapse: collapse; }
  th, td { border: 1px solid #94a3b8; width: 110px; height: 50px; text-align: center; vertical-align: middle; }
  td:first-child { background: #e2e8f0; font-weight: bold; }
</style>
<table>
  <tr><th>Soat</th><th>Dushanba</th><th>Seshanba</th></tr>
  <tr><td>08:30</td><td>Matematika</td><td>Ona tili</td></tr>
  <tr><td>09:20</td><td>Ingliz tili</td><td>Fizika</td></tr>
</table>
```

### 5. Moslashuvchan baholar jadvali · Qiyin

8 ustunli baholar jadvalini yozing (ism va 7 kun). Jadval kamida 720px, tor ekranda o'z konteyneri ichida gorizontal aylantiriladi. Sarlavha qatori to'q fonli; birinchi ustun matni qalin; 5 bahoni yashil, 3 bahoni qizil fonda ko'rsating (class bilan); kataklar matni bir qatorda qolsin.

```solution html
<style>
  .qobiq { overflow-x: auto; border: 1px solid #cbd5e1; border-radius: 8px; }
  table { border-collapse: collapse; min-width: 720px; width: 100%; font-family: Arial; }
  th, td { padding: 8px 10px; border-bottom: 1px solid #e2e8f0; text-align: center; white-space: nowrap; }
  th { background: #1e293b; color: white; }
  td:first-child { text-align: left; font-weight: bold; }
  .b5 { background: #dcfce7; color: #166534; }
  .b3 { background: #fee2e2; color: #991b1b; }
</style>
<div class="qobiq">
  <table>
    <tr><th>Ism</th><th>Du</th><th>Se</th><th>Chor</th><th>Pay</th><th>Ju</th><th>Sha</th><th>Yak</th></tr>
    <tr><td>Aziza Karimova</td><td class="b5">5</td><td>4</td><td class="b5">5</td><td class="b5">5</td><td>4</td><td class="b5">5</td><td>—</td></tr>
    <tr><td>Bobur Aliyev</td><td>4</td><td class="b3">3</td><td>4</td><td class="b5">5</td><td>4</td><td class="b3">3</td><td>—</td></tr>
  </table>
</div>
```
