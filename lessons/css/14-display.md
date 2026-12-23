---
title: Display, visibility va max-width
part: joylashuv
summary: Blok va qator elementlar; display: block, inline, inline-block, none; elementning standart display qiymatini o'zgartirish; display: none va visibility: hidden farqi; width va max-width; markazlangan konteyner
minutes: 20
w3s: css_display css_display_hide css_max-width
---

`display` — sahifa maketini boshqaradigan eng muhim xususiyat. U element qanday joylashishini aytadi: yangi qatordan boshlanib butun kenglikni egallaydimi (blok) yoki matn orasida qator ichida turadimi (inline). Shu bilan birga elementni butunlay yashirish ham mumkin.

## Qoidalar

1. **Blok** elementlar (`div`, `p`, `h1`–`h6`, `ul`, `li`, `form`, `section`) yangi qatordan boshlanadi va butun kenglikni egallaydi.
2. **Inline** elementlar (`span`, `a`, `img`, `strong`, `em`) qator ichida turadi va faqat kontentcha joy oladi. Ularga `width`, `height` va vertikal `margin` ishlamaydi.
3. `display: inline-block` — qator ichida turadi, lekin `width`, `height`, `padding`, `margin` to'liq ishlaydi.
4. Har qanday elementning standart `display` qiymatini o'zgartirish mumkin: `li { display: inline; }`, `a { display: block; }`.
5. `display: none` — element sahifadan butunlay olib tashlanadi, uning joyi ham qolmaydi.
6. `visibility: hidden` — element ko'rinmaydi, lekin **joyi saqlanadi** (bo'sh joy qoladi).
7. `max-width` — tor ekranda element torayadi, keng ekranda esa belgilangan kenglikdan oshmaydi. Qat'iy `width` tor ekranda gorizontal aylantirishga sabab bo'ladi.

## Blok va inline

```html
<style>
  div, p { background: #bfdbfe; border: 1px solid #1d4ed8; margin: 4px 0; }
  span, a, strong { background: #fde68a; border: 1px solid #b45309; }
</style>
<div>div — blok, butun qator</div>
<p>p — blok, yangi qatordan</p>
<p>Paragraf ichida <span>span</span>, <a href="#">havola</a> va <strong>strong</strong> — inline, qator ichida.</p>
```

* ko'k bloklar har biri alohida qatorda va o'ngga qadar cho'zilgan;
* sariq inline elementlar matn bilan bir qatorda, faqat so'zcha joy oladi.

## display qiymatini o'zgartirish

```html
<style>
  .menyu li { display: inline; margin-right: 12px; }
  .bloklar a { display: block; padding: 8px; background: #e2e8f0; margin-bottom: 4px; text-decoration: none; }
  .kvadrat { display: inline-block; width: 70px; height: 70px; margin: 6px; background: #c4b5fd; text-align: center; line-height: 70px; }
  .inline-kvadrat { display: inline; width: 70px; height: 70px; background: #fca5a5; }
</style>
<ul class="menyu"><li>Bosh sahifa</li><li>Maqolalar</li><li>Aloqa</li></ul>
<div class="bloklar"><a href="#">Butun qator havola 1</a><a href="#">Butun qator havola 2</a></div>
<span class="kvadrat">1</span><span class="kvadrat">2</span><span class="kvadrat">3</span>
<p><span class="inline-kvadrat">inline — width va height e'tiborsiz qoldi</span></p>
```

* `li` larni `inline` qilib, vertikal ro'yxat gorizontal menyuga aylandi;
* `a` larni `block` qilib, butun qator bosiladigan havolalar olindi;
* `inline-block` kvadratlar yonma-yon turdi va o'lchamlari ishladi;
* oddiy `inline` da `width: 70px; height: 70px` hech narsa qilmadi.

`display` faqat elementning **ko'rinishini** o'zgartiradi. Inline element ichiga blok element qo'yish (masalan, `<span>` ichida `<div>`) baribir HTML qoidalariga zid bo'lib qolaveradi.

## Yashirish: none va hidden

```html
<style>
  .b { display: inline-block; width: 80px; padding: 14px 0; text-align: center; background: #86efac; margin: 3px; }
  .yoq { display: none; }
  .yashirin { visibility: hidden; }
</style>
<p>Oddiy:</p>
<span class="b">A</span><span class="b">B</span><span class="b">C</span>
<p>B ga display: none — joy ham yo'qoldi:</p>
<span class="b">A</span><span class="b yoq">B</span><span class="b">C</span>
<p>B ga visibility: hidden — bo'sh joy qoldi:</p>
<span class="b">A</span><span class="b yashirin">B</span><span class="b">C</span>
```

* `display: none` — «C» chapga surildi, go'yo «B» umuman yo'q;
* `visibility: hidden` — «B» o'rnida bo'sh joy turibdi;
* ikkala holatda ham element HTML'da qoladi. Ekran o'quvchi dasturlar ikkalasini ham o'qimaydi.

## max-width

Natija oynasini toraytirib ko'ring:

```html
<style>
  .w { width: 500px; background: #fecaca; padding: 10px; margin-bottom: 8px; }
  .mw { max-width: 500px; background: #bbf7d0; padding: 10px; margin: 0 auto 8px; }
</style>
<div class="w">width: 500px — oyna 500px dan tor bo'lsa, blok chetdan chiqib ketadi va pastda aylantirish paydo bo'ladi.</div>
<div class="mw">max-width: 500px; margin: 0 auto — keng oynada markazda 500px, tor oynada oyna kengligicha torayadi.</div>
```

Saytning asosiy konteyneri odatda shunday yoziladi:

```css
.konteyner {
  max-width: 1100px;
  margin: 0 auto;
  padding: 0 16px;
}
```

## Nima qilish kerak

1. Elementni yonma-yon qo'yish kerak bo'lsa-yu, o'lchami ham kerak bo'lsa — `display: inline-block` (keyinchalik flexbox).
2. Butun qator bosiladigan havolalar uchun `display: block` ishlating.
3. Elementni butunlay olib tashlash uchun `display: none`, joyini saqlash uchun `visibility: hidden` tanlang.
4. Sahifa konteyneriga `width` emas, `max-width` va `margin: 0 auto` bering.
5. **F12** → Computed bo'limida elementning `display` qiymatini toping — kutilmagan joylashuvni tushunishga yordam beradi.

## O'zingizni tekshiring

```quiz
? Qaysi element standartda blok?
- `span`
- `a`
+ `p`
- `img`

? Inline elementga qaysi xususiyat ishlamaydi?
- `color`
+ `width`
- `font-size`
- `background-color`

? Element ko'rinmasin, lekin joyi qolsin. Nima yoziladi?
- `display: none;`
+ `visibility: hidden;`
- `opacity: 1;`
- `display: hidden;`

? Yonma-yon turadigan va `height` ishlaydigan elementlar uchun?
- `display: inline;`
- `display: block;`
+ `display: inline-block;`
- `visibility: visible;`

? Tor ekranda torayadigan, keng ekranda 800px dan oshmaydigan blok?
- `width: 800px;`
- `min-width: 800px;`
+ `max-width: 800px;`
- `display: 800px;`
```

## Topshiriqlar

### 1. Gorizontal menyu · Oson

To'rt bandli `ul` ro'yxatni gorizontal menyuga aylantiring: `li` lar `inline`, orasida 16px, markersiz.

```solution html
<style>
  ul { list-style: none; padding: 0; }
  li { display: inline; margin-right: 16px; }
</style>
<ul>
  <li>Bosh sahifa</li>
  <li>Kurslar</li>
  <li>O'qituvchilar</li>
  <li>Aloqa</li>
</ul>
```

### 2. Yashirin xabar · Oson

Uchta paragraf yozing. Ikkinchisi `display: none` bilan yashirilsin. Ostiga yana uchta paragraf yozing, ikkinchisi `visibility: hidden` bo'lsin. Natijadagi farqni kuzating.

```solution html
<p>1-paragraf</p>
<p style="display: none;">2-paragraf (none)</p>
<p>3-paragraf</p>
<hr>
<p>1-paragraf</p>
<p style="visibility: hidden;">2-paragraf (hidden)</p>
<p>3-paragraf</p>
```

### 3. Kartochkalar qatori · O'rtacha

To'rtta `inline-block` kartochka yasang: har biri 140×100px, 10px margin, 10px padding, och fon va 1px chegara, matn tepada. Kartochkalar bir qatorga sig'masa, keyingi qatorga o'tsin.

```solution html
<style>
  .karta {
    display: inline-block;
    width: 140px;
    height: 100px;
    margin: 10px;
    padding: 10px;
    background: #f0f9ff;
    border: 1px solid #7dd3fc;
    vertical-align: top;
  }
</style>
<div class="karta">Matematika</div>
<div class="karta">Fizika</div>
<div class="karta">Kimyo</div>
<div class="karta">Biologiya</div>
```

### 4. Blok havolalar · O'rtacha

Yon menyu yozing: kengligi 200px, ichida 4 ta havola. Havolalar butun kenglikni egallasin (`display: block`), padding 10px, fon `#f1f5f9`, hover'da `#cbd5e1`, chiziqsiz.

```solution html
<style>
  nav { width: 200px; }
  nav a { display: block; padding: 10px; background: #f1f5f9; color: #0f172a; text-decoration: none; margin-bottom: 2px; }
  nav a:hover { background: #cbd5e1; }
</style>
<nav>
  <a href="#">Profil</a>
  <a href="#">Baholar</a>
  <a href="#">Uy vazifalari</a>
  <a href="#">Sozlamalar</a>
</nav>
```

### 5. Markazdagi sahifa · Qiyin

Sahifa maketi yasang: kulrang fonli `body`, ichida `max-width: 600px` li oq konteyner (markazda, padding 20px). Konteyner ichida sarlavha, ikki paragraf va `inline-block` tugmalar qatori (3 ta havola-tugma). Bitta paragraf `visibility: hidden` emas, `display: none` bilan yashirilgan «ma'lumot» bo'lsin — u joy egallamasin.

```solution html
<style>
  body { background: #e2e8f0; font-family: Arial; margin: 0; padding: 20px 0; }
  .konteyner { max-width: 600px; margin: 0 auto; padding: 20px; background: white; box-sizing: border-box; }
  .yashirin { display: none; }
  .tugma { display: inline-block; padding: 8px 14px; margin: 4px 6px 0 0; background: #2563eb; color: white; text-decoration: none; border-radius: 6px; }
</style>
<div class="konteyner">
  <h1>Kurslar</h1>
  <p>Bizning maktabda dasturlash, dizayn va robototexnika kurslari bor.</p>
  <p class="yashirin">Bu ma'lumot hozircha yashirin.</p>
  <p>O'zingizga mos kursni tanlang:</p>
  <a class="tugma" href="#">Dasturlash</a><a class="tugma" href="#">Dizayn</a><a class="tugma" href="#">Robototexnika</a>
</div>
```
