---
title: Jadvallar
part: html-tuzilma
summary: table, tr, td va th, caption, thead, tbody va tfoot, katakchalarni birlashtirish (colspan, rowspan), scope
minutes: 25
---

Dars jadvali, sinf jurnali, futbol turniri natijalari, narxlar ro'yxati — bunday ma'lumot qator va ustunlarda yaxshi o'qiladi. HTML'da buning uchun **jadval** bor. Jadval katakchalardan quriladi: avval qator, keyin uning ichidagi katakchalar.

## Qoidalar

1. Jadval `<table>` ichida yoziladi: har bir qator — `<tr>`, qator ichidagi har bir katakcha — `<td>`.
2. Ustun yoki qator **sarlavhasi** uchun `<td>` o'rniga `<th>` ishlatiladi — brauzer uni qalin va markazda ko'rsatadi.
3. Har bir qatordagi katakchalar soni bir xil bo'lsin (birlashtirilgan katakchalarni ham hisobga olib).
4. Jadval nomi `<caption>` bilan yoziladi va u `<table>` ning **birinchi** bolasi bo'ladi.
5. Katta jadval qismlarga bo'linadi: `<thead>` — sarlavha qatori, `<tbody>` — asosiy ma'lumot, `<tfoot>` — yakun (jami).
6. Katakchalarni birlashtirish: `colspan="2"` — yonma-yon ikki ustunni, `rowspan="2"` — ustma-ust ikki qatorni.
7. `<th>` ga `scope="col"` (ustun sarlavhasi) yoki `scope="row"` (qator sarlavhasi) yoziladi — ekran o'quvchi dasturlar jadvalni to'g'ri o'qiydi.
8. Jadval faqat **jadval shaklidagi ma'lumot** uchun. Sahifa qismlarini joylashtirish uchun jadval ishlatilmaydi — buning uchun CSS bor.

!!! info "Misollardagi style qismi"
    Brauzer jadvalni odatda chiziqlarsiz ko'rsatadi — o'qish qiyin bo'ladi. Shuning uchun misollar boshida chiziq chizadigan kichik `<style>` qismi bor. Bu — CSS, uni 10-darsdan boshlab o'rganamiz. Hozircha unga e'tibor bermang.

## Oddiy jadval

```html
<style>
  table, th, td { border: 1px solid #999; border-collapse: collapse; padding: 6px 10px; }
</style>
<table>
  <tr>
    <th>Ism</th>
    <th>Sinf</th>
    <th>Ball</th>
  </tr>
  <tr>
    <td>Aziza</td>
    <td>7-A</td>
    <td>95</td>
  </tr>
  <tr>
    <td>Bobur</td>
    <td>7-B</td>
    <td>88</td>
  </tr>
</table>
```

* `<table>` — butun jadval;
* `<tr>` (*table row*) — bitta qator. Bu jadvalda uchta qator bor;
* `<th>` (*table header*) — sarlavha katakchasi, `<td>` (*table data*) — oddiy katakcha.

Yangi o'quvchi qo'shing: uchinchi `<tr>` ni nusxalab, ichidagi ma'lumotni o'zgartiring.

## caption, thead, tbody, tfoot

Katta jadvalni qismlarga ajratish uni tushunarli qiladi. Bu qismlar ekranda deyarli ko'rinmaydi, lekin brauzer va ekran o'quvchilar uchun muhim — masalan, uzun jadval chop etilganda `<thead>` har bir varaqda qaytariladi.

```html
<style>
  table, th, td { border: 1px solid #999; border-collapse: collapse; padding: 6px 10px; }
</style>
<table>
  <caption>Do'kondan xaridlar</caption>
  <thead>
    <tr>
      <th scope="col">Mahsulot</th>
      <th scope="col">Soni</th>
      <th scope="col">Narxi</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Daftar</td>
      <td>5</td>
      <td>15 000</td>
    </tr>
    <tr>
      <td>Ruchka</td>
      <td>3</td>
      <td>6 000</td>
    </tr>
  </tbody>
  <tfoot>
    <tr>
      <th scope="row" colspan="2">Jami</th>
      <td>21 000</td>
    </tr>
  </tfoot>
</table>
```

## Katakchalarni birlashtirish

`colspan` katakchani **yon tomonga** cho'zadi, `rowspan` esa **pastga**. Birlashtirilgan joydagi ortiqcha katakchalar o'chiriladi:

```html
<style>
  table, th, td { border: 1px solid #999; border-collapse: collapse; padding: 6px 10px; text-align: center; }
</style>
<table>
  <tr>
    <th>Vaqt</th>
    <th>Dushanba</th>
    <th>Seshanba</th>
  </tr>
  <tr>
    <th>08:30</th>
    <td>Matematika</td>
    <td rowspan="2">Jismoniy tarbiya</td>
  </tr>
  <tr>
    <th>09:20</th>
    <td>Ona tili</td>
  </tr>
  <tr>
    <th>10:10</th>
    <td colspan="2">Katta tanaffus</td>
  </tr>
</table>
```

* `rowspan="2"` — «Jismoniy tarbiya» ikki qatorni egalladi, shuning uchun 09:20 qatorida faqat **bitta** `<td>` qoldi;
* `colspan="2"` — «Katta tanaffus» ikkala kun ustunini egalladi.

!!! tip "Hisoblab tekshiring"
    Har bir qatordagi katakchalarni sanang: oddiy katakcha — 1, `colspan="2"` — 2. Yuqoridan kelgan `rowspan` ham bu qatorda joy egallaydi. Yig'indi har qatorda bir xil (bu jadvalda — 3) bo'lishi kerak.

## Jadval — faqat ma'lumot uchun

Bir paytlar saytlar butun sahifani jadval bilan joylashtirgan: menyu bir katakchada, matn boshqasida. Bugun bunday qilinmaydi: telefonda bunday sahifa sig'maydi, ekran o'quvchilar esa uni noto'g'ri o'qiydi. Sahifani joylashtirish uchun CSS'ning **flexbox** va **grid** usullarini 16–17-darslarda o'rganamiz.

## Nima qilish kerak

1. `jadval.html` faylini yarating va skeletni yozing.
2. O'z dars jadvalingizni tuzing: ustunlar — hafta kunlari, qatorlar — darslar soatlari.
3. Birinchi qatorni `<thead>` ichiga oling va `<th scope="col">` bilan yozing; birinchi ustundagi soatlar — `<th scope="row">`.
4. Jadvalga `<caption>` bilan nom bering.
5. Ikki soatlik darsni `rowspan`, butun qatorni egallagan tanaffusni `colspan` bilan birlashtiring.
6. Har bir qatordagi katakchalar sonini sanab tekshiring va jadvalni brauzerda oching.

## O'zingizni tekshiring

```quiz
? Jadvalning bitta **qatori** qaysi teg bilan yoziladi?
- `<td>`
+ `<tr>`
- `<th>`
- `<row>`

? Ustun sarlavhasi uchun qaysi teg to'g'ri?
- `<td>`
- `<caption>`
+ `<th>`
- `<thead>`
> `<thead>` — sarlavha qatorlari guruhi, sarlavha katakchasining o'zi esa `<th>`.

? Katakcha ikki ustunni egallashi uchun nima yoziladi?
+ `colspan="2"`
- `rowspan="2"`
- `width="2"`
- `span="2"`

? Bu jadvalning ikkinchi qatorida nechta `<td>` bo'lishi kerak?
| <table>
|   <tr><td rowspan="2">A</td><td>B</td><td>C</td></tr>
|   <tr>...</tr>
| </table>
- 3 ta
+ 2 ta
- 1 ta
- 4 ta
> Birinchi ustunni yuqoridan kelgan `rowspan="2"` egallab turibdi, shuning uchun 2 ta katakcha qoladi.

? `<caption>` qayerda yoziladi?
- `</table>` dan keyin
+ `<table>` ning birinchi bolasi sifatida
- `<tfoot>` ichida
- `<head>` ichida

? Qaysi holatda jadval ishlatish **noto'g'ri**?
- Dars jadvali
- Turnir natijalari
+ Sahifada menyu chapda, matn o'ngda turishi uchun
- Narxlar ro'yxati
> Sahifa joylashuvi CSS bilan qilinadi.
```

## Topshiriqlar

Topshiriqlarda ham jadval chiziqlari ko'rinishi uchun yuqoridagi `<style>` qatorini kodingiz boshiga qo'shib qo'ying.

### 1. Sinfdoshlarim · Oson

Uch ustunli jadval yasang: «Ism», «Sevimli fan», «Hobbi». Birinchi qator — sarlavhalar, keyin uchta sinfdoshingiz haqida ma'lumot.

```solution html
<style>
  table, th, td { border: 1px solid #999; border-collapse: collapse; padding: 6px 10px; }
</style>
<table>
  <tr>
    <th>Ism</th>
    <th>Sevimli fan</th>
    <th>Hobbi</th>
  </tr>
  <tr>
    <td>Jasur</td>
    <td>Matematika</td>
    <td>Futbol</td>
  </tr>
  <tr>
    <td>Madina</td>
    <td>Biologiya</td>
    <td>Rasm chizish</td>
  </tr>
  <tr>
    <td>Sardor</td>
    <td>Informatika</td>
    <td>Shaxmat</td>
  </tr>
</table>
```

### 2. Jadvalga nom va tuzilma · Oson

Quyidagi jadvalga `<caption>` («Haftalik ob-havo») qo'shing, birinchi qatorni `<thead>` ga, qolganlarini `<tbody>` ga oling va sarlavha katakchalarini `<th scope="col">` qiling.

```html
<style>
  table, th, td { border: 1px solid #999; border-collapse: collapse; padding: 6px 10px; }
</style>
<table>
  <tr>
    <td>Kun</td>
    <td>Harorat</td>
  </tr>
  <tr>
    <td>Dushanba</td>
    <td>+12°C</td>
  </tr>
  <tr>
    <td>Seshanba</td>
    <td>+15°C</td>
  </tr>
</table>
```

```solution html
<style>
  table, th, td { border: 1px solid #999; border-collapse: collapse; padding: 6px 10px; }
</style>
<table>
  <caption>Haftalik ob-havo</caption>
  <thead>
    <tr>
      <th scope="col">Kun</th>
      <th scope="col">Harorat</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Dushanba</td>
      <td>+12°C</td>
    </tr>
    <tr>
      <td>Seshanba</td>
      <td>+15°C</td>
    </tr>
  </tbody>
</table>
```

### 3. Kantselyariya chegirmasi · O'rtacha

«Mahsulot», «Soni», «Narxi» ustunli jadval: kamida uchta mahsulot. `<tfoot>` da «Jami» so'zi ikki ustunni egallasin (`colspan`), uchinchi ustunda umumiy summa turibdi. Jadvalga nom bering.

```solution html
<style>
  table, th, td { border: 1px solid #999; border-collapse: collapse; padding: 6px 10px; }
</style>
<table>
  <caption>Yangi o'quv yiliga xaridlar</caption>
  <thead>
    <tr>
      <th scope="col">Mahsulot</th>
      <th scope="col">Soni</th>
      <th scope="col">Narxi</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Daftar</td>
      <td>10</td>
      <td>30 000</td>
    </tr>
    <tr>
      <td>Qalam</td>
      <td>5</td>
      <td>10 000</td>
    </tr>
    <tr>
      <td>Kundalik</td>
      <td>1</td>
      <td>25 000</td>
    </tr>
  </tbody>
  <tfoot>
    <tr>
      <th scope="row" colspan="2">Jami</th>
      <td>65 000</td>
    </tr>
  </tfoot>
</table>
```

### 4. Navbatchilik jadvali · O'rtacha

Sinf navbatchiligi jadvali: ustunlar «Kun» va «Navbatchilar». Har kuni ikki o'quvchi navbatchi va har biri alohida qatorda yozilsin, kun nomi esa o'sha ikki qatorni egallasin (`rowspan`). Kamida uch kun.

```solution html
<style>
  table, th, td { border: 1px solid #999; border-collapse: collapse; padding: 6px 10px; }
</style>
<table>
  <caption>Navbatchilik</caption>
  <tr>
    <th scope="col">Kun</th>
    <th scope="col">Navbatchilar</th>
  </tr>
  <tr>
    <th scope="row" rowspan="2">Dushanba</th>
    <td>Aziza</td>
  </tr>
  <tr>
    <td>Bobur</td>
  </tr>
  <tr>
    <th scope="row" rowspan="2">Seshanba</th>
    <td>Madina</td>
  </tr>
  <tr>
    <td>Jasur</td>
  </tr>
  <tr>
    <th scope="row" rowspan="2">Chorshanba</th>
    <td>Dilnoza</td>
  </tr>
  <tr>
    <td>Sardor</td>
  </tr>
</table>
```

### 5. Futbol turniri · Qiyin

Maktab futbol turniri natijalari jadvalini yasang:

* `<caption>` bilan nom; `<thead>`, `<tbody>`, `<tfoot>` qismlari;
* ustunlar: «O'rin», «Jamoa», «O'yinlar», «G'alaba», «Durang», «Mag'lubiyat», «Ochko»;
* sarlavha katakchalarida `scope="col"`, har bir qatordagi jamoa nomi — `<th scope="row">`;
* kamida to'rtta jamoa;
* `<thead>` da ustunlar ustida yana bir qator: «Jamoa» qismi birinchi ikki ustunni, «Natijalar» qismi qolgan beshtasini egallasin (`colspan`);
* `<tfoot>` da butun qatorni egallagan izoh: «G'alaba — 3 ochko, durang — 1 ochko».

```solution html
<style>
  table, th, td { border: 1px solid #999; border-collapse: collapse; padding: 6px 10px; text-align: center; }
</style>
<table>
  <caption>Maktab futbol turniri — 2026</caption>
  <thead>
    <tr>
      <th colspan="2">Jamoa</th>
      <th colspan="5">Natijalar</th>
    </tr>
    <tr>
      <th scope="col">O'rin</th>
      <th scope="col">Jamoa</th>
      <th scope="col">O'yinlar</th>
      <th scope="col">G'alaba</th>
      <th scope="col">Durang</th>
      <th scope="col">Mag'lubiyat</th>
      <th scope="col">Ochko</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>1</td>
      <th scope="row">7-A</th>
      <td>3</td>
      <td>3</td>
      <td>0</td>
      <td>0</td>
      <td>9</td>
    </tr>
    <tr>
      <td>2</td>
      <th scope="row">8-B</th>
      <td>3</td>
      <td>2</td>
      <td>0</td>
      <td>1</td>
      <td>6</td>
    </tr>
    <tr>
      <td>3</td>
      <th scope="row">7-B</th>
      <td>3</td>
      <td>0</td>
      <td>1</td>
      <td>2</td>
      <td>1</td>
    </tr>
    <tr>
      <td>4</td>
      <th scope="row">8-A</th>
      <td>3</td>
      <td>0</td>
      <td>1</td>
      <td>2</td>
      <td>1</td>
    </tr>
  </tbody>
  <tfoot>
    <tr>
      <td colspan="7">G'alaba — 3 ochko, durang — 1 ochko</td>
    </tr>
  </tfoot>
</table>
```
