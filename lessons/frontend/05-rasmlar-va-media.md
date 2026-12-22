---
title: Rasmlar va media
part: html-asoslari
summary: img tegi, alt matni, o'lchamlar, rasm formatlari, figure va figcaption, rasm-havola, video va audio
minutes: 25
---

Rasmsiz sahifa zerikarli ko'rinadi. HTML'da rasm, video va audio qo'shish juda oson — bitta teg yetarli. Lekin rasmni **to'g'ri** qo'shish uchun bir nechta qoidani bilish kerak: ayniqsa, rasm ko'rinmay qolganda yoki uni ko'zi ojiz foydalanuvchi «o'qiganda» nima bo'lishini.

## Qoidalar

1. Rasm `<img src="manzil" alt="tavsif">` bilan qo'shiladi. `<img>` — bo'sh element, yopiluvchi tegi yo'q.
2. `alt` — **majburiy**: rasm yuklanmasa, uning o'rnida shu matn chiqadi; ekran o'quvchi dastur ham shu matnni o'qiydi. Faqat bezak uchun bo'lgan rasmga `alt=""` yoziladi.
3. `alt` rasmda nima borligini qisqa aytsin: «rasm» yoki «foto» so'zlarisiz — «Qorli tog'lar ustida quyosh».
4. `width` va `height` piksellarda, birliksiz yoziladi: `width="300"`. Ular sahifa yuklanayotganda matn «sakrab» ketmasligiga yordam beradi.
5. Formatni to'g'ri tanlang: fotosurat — JPG yoki WebP, shaffof fonli rasm — PNG, logotip va ikonka — SVG.
6. Rasmlarni alohida `rasmlar/` papkasida saqlang; fayl nomlari kichik lotin harflarida, probelsiz: `yozgi-sayohat.jpg`.
7. Izohli rasm `<figure>` ichiga, izoh esa `<figcaption>` ga yoziladi.
8. Video va audio `controls` atributi bilan qo'shiladi — aks holda foydalanuvchi ularni boshqara olmaydi.

## img tegi

```html
<h2>Tog'larda</h2>
<img src="/static/img/frontend/manzara.svg" alt="Qorli tog'lar ustida quyosh" width="320">
<p>Yozda tog'larga sayohatga bordik.</p>
```

* `src` (source — manba) — rasm faylining manzili;
* `alt` (alternative — muqobil) — rasm o'rniga chiqadigan matn;
* `width="320"` — kengligi 320 piksel. Faqat `width` berilsa, balandlik nisbatga qarab o'zi hisoblanadi.

!!! info "Bu darsdagi rasmlar haqida"
    Misollardagi rasmlar Bilimdon saytida saqlangan, shuning uchun manzil `/static/img/frontend/...` ko'rinishida. O'z kompyuteringizda rasmni sahifa yonidagi papkaga qo'yasiz va nisbiy yo'l yozasiz: `src="rasmlar/manzara.jpg"`.

## alt nima uchun kerak?

Quyidagi rasmning manzili xato — fayl topilmaydi. Natijada brauzer rasm o'rniga `alt` matnini ko'rsatadi:

```html
<img src="/static/img/frontend/bunday-rasm-yoq.png" alt="Sinfimizning bitiruv kechasidagi surati" width="300" height="80">
<p>Rasm topilmasa ham, foydalanuvchi u yerda nima borligini biladi.</p>
```

`alt` uch joyda yordam beradi:

* internet sekin bo'lsa yoki rasm o'chirilgan bo'lsa — foydalanuvchi matnni ko'radi;
* ko'zi ojizlar uchun ekran o'quvchi dasturlar `alt` ni ovoz chiqarib o'qiydi;
* Google rasmlar qidiruvi rasm nima haqida ekanini `alt` dan biladi.

## O'lchamlar

```html
<img src="/static/img/frontend/mushuk.svg" alt="Mushuk" width="80">
<img src="/static/img/frontend/mushuk.svg" alt="Mushuk" width="140">
<img src="/static/img/frontend/mushuk.svg" alt="Mushuk" width="200" height="100">
```

Uchinchi rasmga `width` va `height` nisbati asl rasmnikidan boshqacha berildi — rasm cho'zilib ketmasligi uchun brauzer uni joyiga sig'diradi, lekin odatda o'lchamlarni rasmning asl nisbatida bering. `width` ni o'zgartirib ko'ring.

## Rasm formatlari

| Format | Qachon ishlatiladi | Xususiyati |
|---|---|---|
| JPG (JPEG) | Fotosuratlar | Hajmi kichik, shaffoflik yo'q |
| PNG | Skrinshot, shaffof fonli rasm | Sifati yuqori, hajmi kattaroq |
| SVG | Logotip, ikonka, oddiy rasm | Vektor: har qanday o'lchamda tiniq |
| WebP | Zamonaviy saytlar | JPG dan ham yengil, shaffoflik bor |
| GIF | Kichik animatsiya | Ranglar soni cheklangan |

Bu darsdagi rasmlar SVG formatida: ularni qanchalik kattalashtirsangiz ham tiniq qoladi.

## figure va figcaption

Rasmga izoh (sarlavha) kerak bo'lsa, ikkalasi `<figure>` ichiga olinadi. Bu brauzerga «izoh aynan shu rasmga tegishli» deydi:

```html
<figure>
  <img src="/static/img/frontend/olma.svg" alt="Qizil olma" width="150">
  <figcaption>1-rasm. Olmada C vitamini ko'p.</figcaption>
</figure>
```

## Rasm — havola sifatida

Rasmni `<a>` ichiga qo'ysangiz, u bosiladigan bo'ladi. Ko'pincha kichik rasm bosilganda katta rasm ochiladi:

```html
<a href="/static/img/frontend/manzara.svg" target="_blank" rel="noopener">
  <img src="/static/img/frontend/manzara.svg" alt="Tog'lar manzarasi — kattalashtirish uchun bosing" width="160">
</a>
```

## Sekin yuklash

Sahifada rasmlar ko'p bo'lsa, `loading="lazy"` atributi qo'shiladi: brauzer rasmni foydalanuvchi unga yaqinlashgandagina yuklaydi. Sahifa tezroq ochiladi.

```htm
<img src="rasmlar/galereya-1.jpg" alt="Maktab bog'i" width="400" loading="lazy">
```

## Video va audio

```htm
<video src="video/sayohat.mp4" controls width="400" poster="rasmlar/muqova.jpg">
  Brauzeringiz videoni qo'llab-quvvatlamaydi.
</video>

<audio src="audio/qoshiq.mp3" controls></audio>
```

* `controls` — «ijro», «pauza», ovoz tugmalarini ko'rsatadi;
* `poster` — video boshlanguncha ko'rinadigan rasm;
* teglar orasidagi matn faqat juda eski brauzerlarda chiqadi.

YouTube videosini qo'shish uchun YouTube'da video ostidagi **Ulashish → Joylashtirish** (Share → Embed) tugmasi tayyor `<iframe>` kodini beradi — uni sahifangizga nusxalaysiz:

```htm
<iframe width="400" height="225" src="https://www.youtube.com/embed/VIDEO_ID"
        title="Video nomi" allowfullscreen></iframe>
```

!!! warning "Mualliflik huquqi"
    Internetdagi har bir rasmning egasi bor. O'z saytingizda o'zingiz olgan suratlardan yoki bepul foydalanishga ruxsat berilgan saytlardagi rasmlardan foydalaning (masalan, «Unsplash», «Pixabay»).

## Nima qilish kerak

1. `mening-saytim` papkasida `rasmlar` nomli papka yarating.
2. O'zingiz olgan bitta suratni (yoki bepul saytdan rasm) shu papkaga ko'chiring va nomini kichik lotin harflari bilan o'zgartiring: `mening-rasmim.jpg`.
3. `index.html` ga `<img src="rasmlar/mening-rasmim.jpg" alt="...">` qo'shing. `alt` ga rasmda nima borligini yozing.
4. Rasmga `width="300"` bering va brauzerda ko'ring.
5. `src` dagi fayl nomini ataylab buzing — `alt` matni chiqishiga ishonch hosil qiling, keyin tuzating.
6. Rasmni `<figure>` ichiga oling va `<figcaption>` izohini qo'shing.

## O'zingizni tekshiring

```quiz
? Rasm fayli manzili qaysi atributda yoziladi?
- `href`
+ `src`
- `alt`
- `link`

? Rasm yuklanmasa, uning o'rnida nima ko'rinadi?
- `title` matni
+ `alt` matni
- `src` manzili
- Hech narsa
> Shuning uchun `alt` har doim yoziladi.

? Logotip uchun eng mos format qaysi — u har qanday o'lchamda tiniq bo'lishi kerak?
- JPG
- GIF
+ SVG
- BMP
> SVG — vektor format, kattalashtirganda xira bo'lmaydi.

? `<img>` tegi qanday yopiladi?
- `</img>` bilan
- `<img/>` ichida matn bilan
+ Yopilmaydi — u bo'sh element
- `</src>` bilan

? Rasmga izoh qo'shishning to'g'ri usuli qaysi?
- `<img caption="...">`
- `<p>` ni rasmdan oldin yozish
+ `<figure>` ichida `<img>` va `<figcaption>`
- `<title>` tegi
> `<figure>` rasm va izohni bitta birlik qiladi.

? Foydalanuvchi videoni ijro etish va to'xtatish tugmalarini ko'rishi uchun nima yoziladi?
- `play`
+ `controls`
- `buttons`
- `autoplay`
```

## Topshiriqlar

### 1. Mushugim · Oson

Mushuk rasmini (`/static/img/frontend/mushuk.svg`) 150 piksel kenglikda chiqaring. `alt` matnini o'zingiz yozing.

```solution html
<img src="/static/img/frontend/mushuk.svg" alt="Sariq mushuk kulib turibdi" width="150">
```

### 2. Rasmni tuzating · Oson

Quyidagi kodda rasm chiqmayapti va `alt` yo'q. Ikki xatoni tuzating.

```html
<!-- Bu kodda xato bor: rasm ko'rinmayapti -->
<img scr="/static/img/frontend/olma.svg" width="120">
```

```solution html
<img src="/static/img/frontend/olma.svg" alt="Qizil olma" width="120">
```

### 3. Izohli rasm · O'rtacha

«Foydali mevalar» sarlavhasi ostida olma rasmi (`olma.svg`, 120 piksel) izoh bilan (`<figure>` va `<figcaption>`), undan keyin olmaning foydasi haqida paragraf bo'lsin.

```solution html
<h2>Foydali mevalar</h2>
<figure>
  <img src="/static/img/frontend/olma.svg" alt="Bandida bargi bor qizil olma" width="120">
  <figcaption>Olma — eng foydali mevalardan biri.</figcaption>
</figure>
<p>Olmada temir va C vitamini ko'p. Kuniga bitta olma yeyish salomatlik uchun foydali.</p>
```

### 4. Kichik galereya · O'rtacha

Uchta rasmdan (`mushuk.svg`, `olma.svg`, `manzara.svg`) galereya yasang: har biri 120 piksel kenglikda, yonma-yon turadi va bosilganda katta rasm yangi oynada ochiladi. Har bir rasmda mazmunli `alt` bo'lsin.

```solution html
<h2>Galereya</h2>
<a href="/static/img/frontend/mushuk.svg" target="_blank" rel="noopener"><img src="/static/img/frontend/mushuk.svg" alt="Mushuk" width="120"></a>
<a href="/static/img/frontend/olma.svg" target="_blank" rel="noopener"><img src="/static/img/frontend/olma.svg" alt="Olma" width="120"></a>
<a href="/static/img/frontend/manzara.svg" target="_blank" rel="noopener"><img src="/static/img/frontend/manzara.svg" alt="Tog'lar manzarasi" width="120"></a>
<p>Kattalashtirish uchun rasmni bosing.</p>
```

### 5. Sayohat kundaligi · Qiyin

«Yozgi sayohatim» sahifasini yarating (to'liq skelet bilan). Talablar:

* tepada profil rasmi (`avatar.svg`, 64 piksel) va yonida ismingiz yozilgan `<h1>`;
* `<figure>` ichida `manzara.svg` (300 piksel) va izoh, rasm bosilganda katta rasm yangi oynada ochilsin;
* sayohat haqida ikkita paragraf, ulardan birida bitta so'z `<strong>` bilan ajratilgan;
* bitta faqat bezak uchun qo'yilgan rasm (`olma.svg`, 40 piksel) — to'g'ri `alt` qiymati bilan (o'ylab ko'ring: bezak rasmga qanday `alt` yoziladi?);
* barcha rasmlarga `loading="lazy"` (eng tepadagi profil rasmidan tashqari).

```solution html
<!DOCTYPE html>
<html lang="uz">
  <head>
    <meta charset="UTF-8">
    <title>Yozgi sayohatim</title>
  </head>
  <body>
    <h1><img src="/static/img/frontend/avatar.svg" alt="Aziza" width="64"> Aziza Karimova</h1>

    <figure>
      <a href="/static/img/frontend/manzara.svg" target="_blank" rel="noopener">
        <img src="/static/img/frontend/manzara.svg" alt="Chimyon tog'lari, ustida quyosh" width="300" loading="lazy">
      </a>
      <figcaption>Chimyon tog'lari, 2026-yil iyul.</figcaption>
    </figure>

    <p>Yozgi ta'tilda oilam bilan <strong>Chimyon</strong>ga bordik. Tog'da havo salqin va toza edi.</p>
    <p>Eng baland cho'qqiga arqonli yo'l bilan chiqdik va bulutlarni pastda ko'rdik.</p>

    <img src="/static/img/frontend/olma.svg" alt="" width="40" loading="lazy">
  </body>
</html>
```
