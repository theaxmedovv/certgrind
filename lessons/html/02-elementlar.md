---
title: Elementlar va atributlar
part: asoslar
summary: Element tuzilishi, ichma-ich elementlar, bo'sh elementlar, atributlar — href, src, width, height, alt, style, lang, title
minutes: 25
w3s: html_elements html_attributes
---

HTML sahifa elementlardan quriladi. Atributlar esa elementga qo'shimcha ma'lumot beradi: havola qayerga olib borishi, rasm qaysi fayl ekani va hokazo.

## Qoidalar

1. Element = ochiluvchi teg + mazmun + yopiluvchi teg: `<p>Matn</p>`.
2. Elementlar ichma-ich joylashadi. Ichkaridagi element tashqaridagidan **oldin** yopiladi: `<p><b>matn</b></p>`.
3. Bo'sh elementlar (`<br>`, `<hr>`, `<img>`) mazmunsiz bo'ladi va yopiluvchi tegi yo'q.
4. Atribut doim **ochiluvchi** tegda yoziladi: `nomi="qiymat"`.
5. Atribut qiymati qo'shtirnoqda yoziladi. Qiymat ichida qo'shtirnoq bo'lsa, tashqarisiga bittalik tirnoq qo'yiladi: `title='Uning laqabi "Sher"'`.
6. Yopiluvchi tegni tashlab ketmang: ba'zan sahifa to'g'ri ko'rinsa ham, bu xato va kutilmagan natija beradi.
7. Teg va atribut nomlari kichik harflar bilan yoziladi.

## Ichma-ich elementlar

Har bir HTML hujjat ichma-ich elementlardan iborat. Quyidagi misolda `<html>` ichida `<body>`, uning ichida `<h1>` va `<p>`:

```html
<!DOCTYPE html>
<html>
<body>
  <h1>Sarlavha</h1>
  <p>Bu paragrafda <b>qalin</b> so'z bor.</p>
</body>
</html>
```

Bu yerda `<b>` elementi `<p>` ichida joylashgan. Avval ichkaridagi `</b>`, keyin tashqaridagi `</p>` yopiladi.

Noto'g'ri va to'g'ri yozish:

```htm
<p><b>Noto'g'ri</p></b>   <!-- teglar kesishib ketgan -->
<p><b>To'g'ri</b></p>     <!-- avval ichkaridagisi yopilgan -->
```

## Bo'sh elementlar

Mazmuni yo'q elementlar bo'sh element deyiladi. Ular faqat bitta tegdan iborat:

```html
<p>Birinchi qator<br>Ikkinchi qator</p>
<hr>
<p>Chiziqdan keyingi paragraf.</p>
```

* `<br>` — yangi qatorga o'tkazadi;
* `<hr>` — gorizontal chiziq (mavzuni ajratadi).

## Atributlar

Atribut elementga qo'shimcha ma'lumot beradi. Eng ko'p ishlatiladigan atributlar:

| Atribut | Qaysi elementda | Nima qiladi |
|---|---|---|
| `href` | `<a>` | Havola manzili |
| `src` | `<img>` | Rasm fayli manzili |
| `width`, `height` | `<img>` | Rasm kengligi va balandligi (pikselda) |
| `alt` | `<img>` | Rasm ko'rinmasa chiqadigan matn |
| `style` | istalgan | Elementning ko'rinishi (rang, o'lcham) |
| `lang` | `<html>` | Sahifa tili |
| `title` | istalgan | Sichqoncha ustiga borganda chiqadigan izoh |

```html
<a href="https://uz.wikipedia.org">Vikipediyaga o'tish</a>
<p title="Bu izoh sichqoncha ustiga borganda chiqadi">Sichqonchani shu paragraf ustiga olib boring.</p>
<p style="color: red;">Bu paragraf qizil rangda.</p>
<img src="/static/img/frontend/olma.svg" alt="Qizil olma" width="100" height="100">
```

Bu yerda:

* `href` — havola qaysi manzilga olib borishini bildiradi;
* `title` — izoh matni;
* `style="color: red;"` — matn rangini qizil qiladi;
* `src` — rasm fayli, `alt` — rasm tavsifi, `width` va `height` — o'lchami.

### alt atributi

`alt` matni rasm yuklanmasa ko'rinadi. Ko'rish qobiliyati past foydalanuvchilar uchun ekran o'qish dasturi ham shu matnni o'qiydi. Shuning uchun `<img>` da `alt` doim bo'lsin:

```html
<img src="/static/img/frontend/bunday-rasm-yoq.png" alt="Sinfimizning surati" width="200" height="60">
<p>Rasm topilmadi, shuning uchun uning o'rniga alt matni ko'rindi.</p>
```

### lang atributi

`lang` sahifa tilini bildiradi. U `<html>` tegida yoziladi. O'zbek tili uchun `uz`, ingliz tili uchun `en`:

```htm
<!DOCTYPE html>
<html lang="uz">
<body>
  ...
</body>
</html>
```

### Qo'shtirnoqlar

Atribut qiymatini qo'shtirnoqsiz ham yozish mumkin, lekin qiymatda probel bo'lsa, bu xatoga olib keladi. Shuning uchun **doim** qo'shtirnoq qo'ying:

```html
<p title=Maktab>Qo'shtirnoqsiz — ishlaydi, lekin tavsiya qilinmaydi</p>
<p title="Bizning maktab">Qo'shtirnoq bilan — to'g'ri</p>
<p title='Uning laqabi "Sher"'>Qiymat ichida qo'shtirnoq bo'lsa, tashqarida bittalik tirnoq</p>
```

## Nima qilish kerak

1. `index.html` faylingizda `<html>` tegiga `lang="uz"` atributini qo'shing.
2. Sahifaga bitta havola qo'shing: `href` atributida biror sayt manzili bo'lsin.
3. Bitta rasm qo'shing va unga `src`, `alt`, `width`, `height` atributlarini yozing.
4. Bitta paragrafga `title` atributi bilan izoh bering va sichqoncha bilan tekshiring.
5. Kodingizda hamma elementlar to'g'ri yopilganini va ichma-ich tartib buzilmaganini tekshiring.

## O'zingizni tekshiring

```quiz
? Atribut qayerda yoziladi?
+ Ochiluvchi tegda
- Yopiluvchi tegda
- Element mazmunida
- `<head>` ichida

? Qaysi biri bo'sh element (yopiluvchi tegi yo'q)?
- `<p>`
- `<h1>`
+ `<br>`
- `<b>`

? Qaysi yozuv to'g'ri?
- `<p><b>matn</p></b>`
+ `<p><b>matn</b></p>`
- `<p><b>matn</p>`
- `<b><p>matn</b></p>`

? Rasm ko'rinmasa uning o'rniga chiqadigan matn qaysi atributda?
- `src`
- `title`
+ `alt`
- `href`

? Havola manzili qaysi atributda yoziladi?
+ `href`
- `src`
- `link`
- `url`

? Sahifa tilini bildiradigan atribut qaysi?
- `language`
+ `lang`
- `title`
- `style`
```

## Topshiriqlar

### 1. Havola · Oson

`https://www.w3schools.com` saytiga havola yarating. Havola matni: «W3Schools saytiga o'tish». Havolaga `title` atributi bilan «Ingliz tilidagi darsliklar» izohini bering.

```solution html
<a href="https://www.w3schools.com" title="Ingliz tilidagi darsliklar">W3Schools saytiga o'tish</a>
```

### 2. Rasm · Oson

`/static/img/frontend/mushuk.svg` rasmini sahifaga qo'ying: kengligi 150, balandligi 150, `alt` matni «Sariq mushuk».

```solution html
<img src="/static/img/frontend/mushuk.svg" alt="Sariq mushuk" width="150" height="150">
```

### 3. Ichma-ich xatolar · O'rtacha

Kodda teglar noto'g'ri yopilgan va atribut qo'shtirnoqsiz yozilgan. Tuzating.

```html
<!-- Bu kodda xato bor: uni tuzating -->
<p>Bugun <b>havo <i>juda</b> issiq</i>.</p>
<p title=Bizning sinf>7-A sinf</p>
```

```solution html
<p>Bugun <b>havo <i>juda</i></b> <i>issiq</i>.</p>
<p title="Bizning sinf">7-A sinf</p>
```

### 4. Rangli paragraflar · O'rtacha

Uchta paragraf yozing. Har biriga `style` atributi bilan rang bering: birinchisi ko'k (`blue`), ikkinchisi yashil (`green`), uchinchisi to'q sariq (`orange`). Har bir paragrafga `title` atributi bilan rang nomini yozing. Paragraflar orasiga `<hr>` qo'ying.

```solution html
<p style="color: blue;" title="Ko'k">Osmon ko'k rangda.</p>
<hr>
<p style="color: green;" title="Yashil">O't yashil rangda.</p>
<hr>
<p style="color: orange;" title="To'q sariq">Apelsin to'q sariq rangda.</p>
```

### 5. Kitob kartochkasi · Qiyin

To'liq HTML hujjat yozing (`lang="uz"` bilan):

* sarlavha `h1`: kitob nomi;
* rasm: `/static/img/frontend/manzara.svg`, kengligi 300, `alt` matni bilan;
* paragraf: muallif ismi qalin (`<b>`) yozilgan bo'lsin;
* paragraf: kitob haqida qisqa ma'lumot, ichida `<br>` bilan ikki qator;
* havola: kitob haqida Vikipediya sahifasiga, `title` izohi bilan.

```solution html
<!DOCTYPE html>
<html lang="uz">
<head>
  <title>O'tkan kunlar</title>
</head>
<body>
  <h1>O'tkan kunlar</h1>
  <img src="/static/img/frontend/manzara.svg" alt="Kitob muqovasi o'rnida manzara" width="300">
  <p>Muallif: <b>Abdulla Qodiriy</b></p>
  <p>O'zbek adabiyotidagi birinchi roman.<br>1926-yilda kitob bo'lib chiqqan.</p>
  <a href="https://uz.wikipedia.org/wiki/O%CA%BBtkan_kunlar" title="Vikipediyada o'qish">Kitob haqida batafsil</a>
</body>
</html>
```
