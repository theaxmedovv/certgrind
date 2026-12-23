---
title: Rasmlar
part: kontent
summary: img tegi — src, alt, width, height; rasm o'lchami; rasm havola; float bilan matn yonida; rasm xaritasi map va area; fon rasmi; picture elementi
minutes: 30
w3s: html_images html_images_imagemap html_images_background html_images_picture
---

Rasmlar sahifani tushunarli va chiroyli qiladi. Rasm `<img>` tegi bilan qo'yiladi. Bu darsda rasm qo'yish, uning o'lchami, rasmning bosiladigan qismlari (rasm xaritasi), fon rasmi va ekranga qarab rasm tanlash (`<picture>`) o'rganiladi.

## Qoidalar

1. Rasm: `<img src="fayl" alt="tavsif">`. `<img>` bo'sh element — yopiluvchi tegi yo'q.
2. `src` — rasm fayli manzili, `alt` — rasm tavsifi. Ikkalasi ham **majburiy**.
3. Rasm o'lchamini oldindan bering (`width` va `height`): shunda sahifa yuklanayotganda matn sakramaydi.
4. Rasm sahifaga ko'chirilmaydi — brauzer uni `src` manzilidan har safar yuklaydi. Manzil noto'g'ri bo'lsa, rasm o'rnida `alt` matni chiqadi.
5. Rasm formatlari: `.jpg` (fotosurat), `.png` (shaffof fon), `.gif` (oddiy animatsiya), `.svg` (vektor, kattalashtirsa buzilmaydi), `.webp` (kichik hajmli).
6. Juda katta rasm sahifani sekinlashtiradi: rasmni kerakli o'lchamda saqlang.

## img tegi va o'lcham

```html
<img src="/static/img/frontend/manzara.svg" alt="Tog'lar va quyosh" width="240" height="150">
<img src="/static/img/frontend/olma.svg" alt="Qizil olma" style="width: 100px; height: 100px;">
```

O'lchamni ikki usulda berish mumkin:

* `width` va `height` atributlari — pikselda, birlik yozilmaydi: `width="240"`;
* `style` atributi — CSS bilan: `style="width: 100px;"`.

`style` usuli afzal: sayt CSS fayli rasmlar o'lchamini o'zgartirsa ham, inline `style` ustun turadi.

Faqat `width` berilsa, balandlik nisbat saqlangan holda o'zi hisoblanadi:

```html
<img src="/static/img/frontend/manzara.svg" alt="Tog'lar va quyosh" style="width: 120px;">
<img src="/static/img/frontend/manzara.svg" alt="Tog'lar va quyosh" style="width: 300px;">
```

### Boshqa papka va boshqa saytdagi rasm

```htm
<img src="rasmlar/mushuk.jpg" alt="Mushuk">                 <!-- shu saytdagi rasmlar papkasidan -->
<img src="https://www.w3schools.com/images/w3schools_green.jpg" alt="W3Schools logotipi">  <!-- boshqa saytdan -->
```

Boshqa saytdagi rasmni ishlatishda ehtiyot bo'ling: u o'chirilishi yoki o'zgartirilishi mumkin, mualliflik huquqi ham bor.

### Rasm havola va matn yonida rasm

Rasmni havola qilish uchun uni `<a>` ichiga qo'ying. Rasmni matnning chap yoki o'ng tomoniga qo'yish uchun CSS `float` ishlatiladi:

```html
<p>
  <img src="/static/img/frontend/mushuk.svg" alt="Mushuk" style="float: right; width: 90px; height: 90px;">
  Bu paragrafda rasm o'ng tomonda turibdi, matn esa uning chap tomonidan aylanib o'tadi.
  Mushuklar uy hayvonlari ichida eng mashhurlaridan biri.
</p>
<p>
  <img src="/static/img/frontend/olma.svg" alt="Olma" style="float: left; width: 90px; height: 90px;">
  Bu paragrafda esa rasm chap tomonda. float qiymatlari: left va right.
</p>
```

## Rasm xaritasi: map va area

Rasm xaritasi — rasmning turli qismlari turli havolalarga olib boradi. U uchta qismdan iborat:

* `<img usemap="#nomi">` — rasm va xarita nomi;
* `<map name="nomi">` — xarita;
* `<area>` — bosiladigan joy: shakli (`shape`), koordinatalari (`coords`) va havolasi (`href`).

```html
<img src="/static/img/frontend/manzara.svg" alt="Manzara" usemap="#manzara-xarita" width="480" height="300">
<map name="manzara-xarita">
  <area shape="circle" coords="380,70,40" href="https://uz.wikipedia.org/wiki/Quyosh" alt="Quyosh" target="_blank">
  <area shape="rect" coords="0,200,480,300" href="https://uz.wikipedia.org/wiki/Tog" alt="Tog'lar" target="_blank">
</map>
<p>Quyoshni yoki pastdagi tog'larni bosing.</p>
```

`shape` qiymatlari va `coords` ma'nosi:

| shape | coords | Ma'nosi |
|---|---|---|
| `rect` | `x1,y1,x2,y2` | To'rtburchak: chap yuqori va o'ng pastki burchak |
| `circle` | `x,y,r` | Doira: markaz va radius |
| `poly` | `x1,y1,x2,y2,...` | Ko'pburchak: hamma uchlari |
| `default` | — | Rasmning qolgan hamma qismi |

Koordinatalar rasmning chap yuqori burchagidan pikselda hisoblanadi.

## Fon rasmi

Elementga fon rasmi CSS'ning `background-image` xususiyati bilan beriladi:

```html
<div style="background-image: url('/static/img/frontend/manzara.svg'); padding: 40px; color: #0f172a;">
  <h2>Fon rasmi ustidagi sarlavha</h2>
  <p>Bu matn rasm ustida turibdi.</p>
</div>
```

Rasm elementdan kichik bo'lsa, u takrorlanadi. Takrorlanishni to'xtatish va rasmni butun elementga yoyish:

```html
<style>
  .banner {
    background-image: url('/static/img/frontend/manzara.svg');
    background-repeat: no-repeat;
    background-size: cover;
    padding: 60px 20px;
  }
</style>
<div class="banner">
  <h2>Butun maydonni qoplagan fon</h2>
</div>
```

* `background-repeat: no-repeat` — takrorlamaslik;
* `background-size: cover` — rasm butun elementni qoplaydi (ortiqcha qismi kesiladi);
* `background-size: 100% 100%` — rasm element o'lchamiga cho'ziladi.

Butun sahifa foni uchun `background-image` ni `body` ga yozing va `background-attachment: fixed` qo'shing — sahifa aylantirilganda fon joyida turadi.

## picture elementi

`<picture>` ekran o'lchamiga qarab turli rasmlarni ko'rsatadi. Brauzer birinchi mos kelgan `<source>` ni oladi; hech biri mos kelmasa, `<img>` ko'rsatiladi:

```html
<picture>
  <source media="(min-width: 650px)" srcset="/static/img/frontend/manzara.svg">
  <source media="(min-width: 400px)" srcset="/static/img/frontend/mushuk.svg">
  <img src="/static/img/frontend/olma.svg" alt="Ekran o'lchamiga qarab o'zgaradigan rasm" style="width: 200px;">
</picture>
<p>Natija oynasini kengaytiring yoki «telefon» ko'rinishiga o'ting — rasm almashadi.</p>
```

`<picture>` ishlatiladigan ikki holat:

* **kichik ekranga kichik rasm** — telefonda katta rasm yuklanmaydi, sahifa tezroq ochiladi;
* **format tanlash** — yangi formatni (`.webp`) qo'llamaydigan eski brauzerlarga `.jpg` beriladi.

```htm
<picture>
  <source srcset="rasm.webp" type="image/webp">
  <img src="rasm.jpg" alt="Rasm">
</picture>
```

`<img>` doim `<picture>` ning oxirgi elementi bo'lsin.

## Nima qilish kerak

1. Saytingizda `rasmlar` papkasini yarating va unga 2–3 ta rasm qo'ying.
2. `index.html` ga ulardan birini `<img>` bilan qo'ying: `src`, `alt`, `width`, `height` bo'lsin.
3. Bitta rasmni havola qiling va boshqa bir rasmni `float: right` bilan matn yoniga qo'ying.
4. Sarlavha blokiga `background-image` bilan fon rasmi bering.
5. Natija oynasidagi xarita misolida `coords` qiymatlarini o'zgartirib, bosiladigan joyni siljiting.

## O'zingizni tekshiring

```quiz
? Rasm fayli manzili qaysi atributda?
+ `src`
- `href`
- `alt`
- `file`

? `alt` atributi nima uchun kerak?
- Rasm o'lchamini berish uchun
+ Rasm ko'rinmasa yoki ekran o'qish dasturi uchun tavsif berish
- Rasmni havola qilish uchun
- Rasm formatini tanlash uchun

? Rasm xaritasida doira shaklidagi joy qanday yoziladi?
- `shape="rect" coords="x,y,r"`
+ `shape="circle" coords="x,y,r"`
- `shape="round" coords="x,y"`
- `shape="poly" coords="r"`

? Fon rasmi takrorlanmasligi uchun?
- `background-size: cover;`
+ `background-repeat: no-repeat;`
- `background-image: none;`
- `repeat: false;`

? `<picture>` ichida qaysi element oxirida turishi kerak?
- `<source>`
+ `<img>`
- `<map>`
- `<area>`

? Kattalashtirganda buzilmaydigan vektor rasm formati qaysi?
- `.jpg`
- `.png`
+ `.svg`
- `.gif`
```

## Topshiriqlar

### 1. Rasm va tavsif · Oson

`/static/img/frontend/olma.svg` rasmini 150×150 o'lchamda qo'ying, `alt` matni bilan. Rasm ostida paragraf: «Olmada C vitamini ko'p».

```solution html
<img src="/static/img/frontend/olma.svg" alt="Qizil olma" width="150" height="150">
<p>Olmada C vitamini ko'p.</p>
```

### 2. Uchta o'lcham · Oson

Bitta rasmni (`manzara.svg`) uch xil kenglikda qo'ying: 100px, 200px va 300px. O'lchamni `style` bilan bering, balandlikni bermang.

```solution html
<img src="/static/img/frontend/manzara.svg" alt="Manzara, kichik" style="width: 100px;">
<img src="/static/img/frontend/manzara.svg" alt="Manzara, o'rtacha" style="width: 200px;">
<img src="/static/img/frontend/manzara.svg" alt="Manzara, katta" style="width: 300px;">
```

### 3. Profil kartochkasi · O'rtacha

`avatar.svg` rasmini 100×100 o'lchamda chap tomonga (`float: left`) qo'ying, yonida ism `h3` va qisqa ma'lumot paragrafi bo'lsin. Rasm bilan matn orasida 15px bo'shliq bo'lsin (`margin-right`).

```solution html
<img src="/static/img/frontend/avatar.svg" alt="Aziza Karimovaning rasmi" style="float: left; width: 100px; height: 100px; margin-right: 15px;">
<h3>Aziza Karimova</h3>
<p>7-A sinf o'quvchisi. Dasturlash va matematikaga qiziqadi.</p>
```

### 4. Fonli banner · O'rtacha

`div` banner yasang: fon rasmi `manzara.svg`, takrorlanmasin va butun maydonni qoplasin, padding 50px. Ichida oq rangli `h1` va paragraf bo'lsin; matn o'qilishi uchun `h1` ga yarim shaffof qora fon bering (`rgba(0, 0, 0, 0.5)`).

```solution html
<div style="background-image: url('/static/img/frontend/manzara.svg'); background-repeat: no-repeat; background-size: cover; padding: 50px;">
  <h1 style="color: white; background-color: rgba(0, 0, 0, 0.5); padding: 10px;">Yozgi lager</h1>
  <p>Tog'larda dam olish — iyul oyida.</p>
</div>
```

### 5. Rasm xaritasi · Qiyin

`mushuk.svg` (240×240) rasmidan xarita yasang:

* chap quloq — to'rtburchak `0,0,120,100`, havolasi `https://uz.wikipedia.org/wiki/Quloq`;
* o'ng quloq — to'rtburchak `120,0,240,100`, havolasi xuddi shu;
* yuzning pastki qismi — doira `120,150,60`, havolasi `https://uz.wikipedia.org/wiki/Mushuk`;
* hamma `area` lar yangi yorliqda ochilsin va har birida `alt` bo'lsin;
* rasm ostida qaysi joyni bosish mumkinligini yozing.

```solution html
<img src="/static/img/frontend/mushuk.svg" alt="Mushuk" usemap="#mushuk-xarita" width="240" height="240">
<map name="mushuk-xarita">
  <area shape="rect" coords="0,0,120,100" href="https://uz.wikipedia.org/wiki/Quloq" alt="Chap quloq" target="_blank">
  <area shape="rect" coords="120,0,240,100" href="https://uz.wikipedia.org/wiki/Quloq" alt="O'ng quloq" target="_blank">
  <area shape="circle" coords="120,150,60" href="https://uz.wikipedia.org/wiki/Mushuk" alt="Mushuk yuzi" target="_blank">
</map>
<p>Quloqlarni yoki yuzni bosing.</p>
```
