---
title: Moslashuvchan rasm, video, freymvorklar va shablonlar
part: responsive
summary: Moslashuvchan rasm — max-width: 100% va height: auto; width va height atributlari (sahifa sakramasligi uchun); aspect-ratio; ekranga qarab har xil rasm — <picture>, srcset va sizes; fon rasmlarini media query bilan almashtirish; moslashuvchan video va iframe (aspect-ratio: 16 / 9); CSS freymvorklar (Bootstrap, Tailwind) va shablonlar — qachon kerak
minutes: 30
w3s: css_rwd_images css_rwd_videos css_rwd_frameworks css_rwd_templates
---

Moslashuvchan sahifaning eng ko'p muammo chiqaradigan qismi — rasmlar va videolar. Ular o'z o'lchamiga ega: 1200px li rasm telefon ekraniga sig'maydi va sahifani yon tomonga surib yuboradi. Bu darsda rasm va videolarni har qanday ekranga moslash, telefon uchun kichikroq rasm yuklash, hamda tayyor CSS freymvorklar va shablonlar haqida gaplashamiz.

## Qoidalar

1. Asosiy qoida: `img, video { max-width: 100%; height: auto; }` — media konteynerdan kengayib ketmaydi va nisbati saqlanadi.
2. `<img>` ga `width` va `height` atributlarini yozing (asl o'lcham): brauzer rasm yuklanmasdan oldin joy ajratadi va sahifa «sakramaydi». CSS'dagi `height: auto` nisbatni baribir moslaydi.
3. `aspect-ratio: 16 / 9;` — elementga nisbat beradi: kenglik o'zgarsa, balandlik o'zi hisoblanadi. `object-fit: cover` bilan birga rasm kartalari uchun qulay.
4. `srcset` va `sizes` — brauzer ekran o'lchamiga qarab bir nechta rasmdan eng mosini tanlaydi: `<img src="kichik.jpg" srcset="kichik.jpg 480w, katta.jpg 1200w" sizes="(max-width: 600px) 100vw, 50vw" alt="...">`.
5. `<picture>` va `<source media="...">` — ekranga qarab butunlay boshqa rasm (masalan, telefonda kesilgan kvadrat variant). Oxirida doim oddiy `<img>` bo'ladi.
6. Video va `iframe` (YouTube, xarita) uchun: `width: 100%; aspect-ratio: 16 / 9; height: auto;` (iframe'da `height: auto` o'rniga faqat `aspect-ratio`).
7. CSS freymvorklar (Bootstrap, Tailwind CSS va boshqalar) tayyor to'r va komponentlar beradi; ularni ishlatishdan oldin oddiy CSS asoslarini — flexbox, grid, media query'ni bilish kerak.

## Moslashuvchan rasm

```html
<style>
  .orovchi { width: 260px; padding: 6px; border: 2px dashed #94a3b8; margin-bottom: 10px; font: 12px Arial; }
  .yomon img { width: 400px; }
  .yaxshi img { max-width: 100%; height: auto; display: block; }
  .nisbat img { width: 100%; aspect-ratio: 1 / 1; object-fit: cover; display: block; border-radius: 8px; }
</style>
<div class="orovchi yomon">width: 400px — chiqib ketdi<img src="/static/img/frontend/manzara.svg" alt="Manzara — chiqib ketgan" width="400" height="250"></div>
<div class="orovchi yaxshi">max-width: 100% — sig'di<img src="/static/img/frontend/manzara.svg" alt="Manzara — sig'gan" width="400" height="250"></div>
<div class="orovchi nisbat">aspect-ratio: 1 / 1 — kvadrat<img src="/static/img/frontend/manzara.svg" alt="Manzara — kvadrat" width="400" height="250"></div>
```

* birinchi rasm qat'iy kenglikda — o'rovchidan chiqib ketdi;
* ikkinchisi `max-width: 100%` bilan o'rovchiga sig'di, `height: auto` nisbatni saqladi;
* uchinchisida `aspect-ratio: 1 / 1` va `object-fit: cover` — rasm kvadrat qilib kesildi, kenglik o'zgarsa ham kvadrat qoladi;
* hamma `<img>` da `width` va `height` atributlari bor — joy oldindan ajratiladi.

## srcset, sizes va picture

Natija oynasida faqat bitta rasm bor, shuning uchun bu kodni o'qib tushunamiz:

```css
/* HTML (rasm fayllari: manzara-480.jpg, manzara-800.jpg, manzara-1200.jpg):

<img src="manzara-800.jpg"
     srcset="manzara-480.jpg 480w, manzara-800.jpg 800w, manzara-1200.jpg 1200w"
     sizes="(max-width: 600px) 100vw, (max-width: 1000px) 50vw, 600px"
     width="1200" height="750" alt="Tog' manzarasi">

   srcset — fayllar va ularning haqiqiy kengligi (w — piksel);
   sizes  — rasm sahifada qancha joy egallashi:
            600px gacha ekranning to'liq kengligi (100vw),
            1000px gacha yarmi (50vw), undan keyin 600px;
   Brauzer shu ma'lumot va ekran zichligiga qarab eng mos faylni o'zi tanlaydi.
   Telefon 480 yoki 800 li faylni yuklaydi — trafik tejaladi. */
```

```html
<style>
  .rasm-blok { max-width: 360px; font: 13px Arial; }
  .rasm-blok img { display: block; width: 100%; height: auto; border-radius: 10px; }
</style>
<div class="rasm-blok">
  <picture>
    <source media="(max-width: 500px)" srcset="/static/img/frontend/olma.svg">
    <img src="/static/img/frontend/manzara.svg" alt="Keng ekranda manzara, tor ekranda olma" width="400" height="250">
  </picture>
  <p>Natija oynasini 500px dan toraytiring — rasm almashadi.</p>
</div>
```

* `<picture>` ichidagi `<source>` lar tepadan pastga tekshiriladi; `media` sharti birinchi to'g'ri kelgan manba ishlatiladi;
* hech biri to'g'ri kelmasa — oxirgi `<img>` dagi `src`; `alt` va CSS uslubi ham shu `<img>` ga yoziladi;
* odatda telefon uchun kvadrat yoki kesilgan variant, kompyuter uchun keng rasm beriladi.

### Fon rasmini almashtirish

```html
<style>
  .banner { height: 160px; border-radius: 10px; display: flex; align-items: flex-end; padding: 12px; color: white; font: bold 18px Arial;
            background: #0f172a url("/static/img/frontend/olma.svg") right 12px center / 100px no-repeat; }
  @media (min-width: 600px) {
    .banner { background: linear-gradient(rgba(0, 0, 0, 0.3), rgba(0, 0, 0, 0.3)), url("/static/img/frontend/manzara.svg") center / cover; }
  }
</style>
<div class="banner">Kuzgi lager</div>
```

Telefonda kichik ikonka va to'q fon, 600px dan keng ekranda to'liq manzara. Media query sharti to'g'ri kelmasa, katta fon rasmi umuman yuklanmaydi.

## Moslashuvchan video

```html
<style>
  .video { width: 100%; max-width: 480px; height: auto; aspect-ratio: 16 / 9; border-radius: 10px; background: #000; display: block; }
  .xarita { width: 100%; max-width: 480px; aspect-ratio: 4 / 3; border: 0; border-radius: 10px; margin-top: 10px; display: block; background: #e2e8f0; }
</style>
<video class="video" controls muted playsinline>
  <source src="https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.webm" type="video/webm">
  <source src="https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.mp4" type="video/mp4">
  Brauzeringiz videoni qo'llamaydi.
</video>
<iframe class="xarita" title="Joylashuv xaritasi (namuna)" srcdoc="&lt;p style='font:14px Arial;padding:10px'&gt;Bu yerda xarita yoki YouTube videosi bo'ladi&lt;/p&gt;"></iframe>
```

* video kengligi konteynerga moslashadi, balandligi `aspect-ratio: 16 / 9` dan hisoblanadi;
* `iframe` (YouTube, Google xarita) ning o'z `width`/`height` atributlari moslashmaydi — CSS'da `width: 100%` va `aspect-ratio` beriladi;
* eski usulda buning uchun `padding-top: 56.25%` li o'rovchi ishlatilardi; bugun `aspect-ratio` yetarli.

## Freymvorklar va shablonlar

CSS freymvork — tayyor class'lar to'plami. Masalan, Bootstrap'da 12 ustunli to'r (53-dars) va tugmalar shunday yoziladi:

```css
/* Bootstrap (CDN orqali ulanadi):
   <div class="container">
     <div class="row">
       <div class="col-12 col-md-8">Asosiy qism</div>
       <div class="col-12 col-md-4">Yon panel</div>
     </div>
     <button class="btn btn-primary">Yuborish</button>
   </div>

   col-12    — telefonda 12 ustundan 12 tasi (to'liq);
   col-md-8  — o'rta ekrandan (768px) boshlab 8 ta ustun;
   btn btn-primary — tayyor ko'k tugma.

   Tailwind CSS — har bir xususiyat uchun kichik class:
   <div class="grid grid-cols-1 md:grid-cols-3 gap-4 p-4">...</div>
   (Bilimdon platformasining o'zi ham Tailwind bilan yozilgan.) */
```

| | O'z CSS'ingiz | Freymvork |
|---|---|---|
| Boshlash tezligi | sekinroq | tez — hammasi tayyor |
| Ko'rinish | noyob | boshqa saytlarga o'xshab qolishi mumkin |
| Hajm | faqat kerakli qoidalar | ortiqcha kod bo'lishi mumkin |
| O'rganish | CSS'ning o'zi | CSS + freymvork class'lari |

**Shablon** — tayyor sahifa maketi (sarlavha, banner, kartalar, pastki qism). Uni yuklab olib, matn va rasmlarni o'zgartirish mumkin. Shablon tanlashda tekshiring: telefonda ochilishi, litsenziyasi (bepul ishlatishga ruxsat) va kodi tushunarli ekani.

Maslahat: avval oddiy CSS bilan bir nechta moslashuvchan sahifa yasang. Flexbox, grid va media query'ni tushungandan keyin freymvorkni o'rganish bir necha kun oladi va siz uning ichida nima bo'layotganini bilasiz.

## Nima qilish kerak

1. Saytingiz CSS'iga `img, video { max-width: 100%; height: auto; }` qoidasini qo'shing.
2. Har bir `<img>` ga asl `width` va `height` atributlarini yozing.
3. Kartalardagi rasmlar uchun `aspect-ratio` va `object-fit: cover` ishlating.
4. Katta rasmlarni bir necha o'lchamda saqlab, `srcset` va `sizes` bilan ulang.
5. Video va `iframe` larga `width: 100%` va `aspect-ratio: 16 / 9` bering.

## O'zingizni tekshiring

```quiz
? Rasm konteynerdan kengayib ketmasligi va nisbati saqlanishi uchun?
- `width: 100vw;`
+ `max-width: 100%; height: auto;`
- `overflow: hidden;`
- `object-fit: fill;`

? Nega `<img>` ga `width` va `height` atributlari yoziladi?
+ Brauzer rasm yuklanmasdan oldin joy ajratadi va sahifa sakramaydi
- Rasm doim shu o'lchamda qoladi
- Rasm tezroq yuklanadi
- Rasm sifati oshadi

? Elementga 16:9 nisbat berish uchun?
- `ratio: 16 9;`
+ `aspect-ratio: 16 / 9;`
- `height: 16 / 9;`
- `proportion: 16:9;`

? `srcset` nima qiladi?
- Rasmni avtomatik kichraytiradi
+ Brauzerga bir nechta rasm faylini taklif qiladi, u eng mosini tanlaydi
- Rasmga chegara beradi
- Rasmni fon qiladi

? Telefonda butunlay boshqa rasm ko'rsatish uchun qaysi element?
- `<figure>`
+ `<picture>` va `<source media="...">`
- `<img media="...">`
- `<video>`
```

## Topshiriqlar

### 1. Moslashuvchan rasm · Oson

`manzara.svg` rasmini `width="800" height="500"` atributlari bilan qo'ying va CSS bilan moslashuvchan qiling: `max-width: 100%; height: auto; display: block;`, 12px yumaloq burchak.

```solution html
<style>
  img { max-width: 100%; height: auto; display: block; border-radius: 12px; }
</style>
<img src="/static/img/frontend/manzara.svg" alt="Tog' manzarasi" width="800" height="500">
```

### 2. Kvadrat kartalar · Oson

Uchta rasm kartasi (`repeat(auto-fit, minmax(140px, 1fr))` grid): rasmlar `aspect-ratio: 1 / 1` va `object-fit: cover` bilan kvadrat.

```solution html
<style>
  .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(140px, 1fr)); gap: 10px; }
  .grid img { width: 100%; aspect-ratio: 1 / 1; object-fit: cover; border-radius: 10px; display: block; }
</style>
<div class="grid">
  <img src="/static/img/frontend/manzara.svg" alt="Manzara" width="400" height="250">
  <img src="/static/img/frontend/mushuk.svg" alt="Mushuk" width="300" height="300">
  <img src="/static/img/frontend/olma.svg" alt="Olma" width="300" height="300">
</div>
```

### 3. Moslashuvchan video · O'rtacha

MDN'dagi `flower.mp4` videosini `controls` bilan qo'ying: kengligi konteynerga teng, eng ko'pi 560px, nisbati 16:9, markazda, 10px yumaloq burchak.

```solution html
<style>
  video { display: block; width: 100%; max-width: 560px; height: auto; aspect-ratio: 16 / 9; margin: 0 auto; border-radius: 10px; background: #000; }
</style>
<video controls muted playsinline>
  <source src="https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.mp4" type="video/mp4">
  Brauzeringiz videoni qo'llamaydi.
</video>
```

### 4. picture bilan almashuvchi rasm · O'rtacha

`<picture>` yasang: 600px dan tor ekranda `mushuk.svg`, kengroqda `manzara.svg` ko'rinsin. Rasm moslashuvchan va ostida izoh bo'lsin (`<figure>` va `<figcaption>`).

```solution html
<style>
  figure { max-width: 400px; margin: 0; font-family: Arial; }
  figure img { display: block; width: 100%; height: auto; border-radius: 10px; }
</style>
<figure>
  <picture>
    <source media="(max-width: 600px)" srcset="/static/img/frontend/mushuk.svg">
    <img src="/static/img/frontend/manzara.svg" alt="Tor ekranda mushuk, keng ekranda manzara" width="400" height="250">
  </picture>
  <figcaption>Oyna kengligiga qarab rasm almashadi.</figcaption>
</figure>
```

### 5. Moslashuvchan media sahifasi · Qiyin

«Galereya» sahifasi yasang: tepada banner (telefonda to'q fonli kichik olma ikonkasi, 700px dan `manzara.svg` `cover` fon — media query bilan fon almashinadi), o'rtada rasm to'ri (`repeat(auto-fill, minmax(150px, 1fr))`, rasmlar `aspect-ratio: 4 / 3`, `object-fit: cover`, hover'da 1.05 marta kattalashadi), pastda 16:9 nisbatli moslashuvchan video. Hamma `<img>` da `width`, `height` va `alt` bo'lsin, sahifa 320px da yon tomonga surilmasin.

```solution html
<style>
  * { box-sizing: border-box; }
  body { margin: 0; font-family: Arial; }
  .banner { display: flex; align-items: center; padding: 20px; min-height: 120px; color: white; font-size: 22px; font-weight: bold;
            background: #0f172a url("/static/img/frontend/olma.svg") right 16px center / 60px no-repeat; }
  @media (min-width: 700px) {
    .banner { min-height: 220px; background: linear-gradient(rgba(0, 0, 0, 0.35), rgba(0, 0, 0, 0.35)), url("/static/img/frontend/manzara.svg") center / cover; }
  }
  .konteyner { width: min(100% - 2rem, 1000px); margin: 20px auto; }
  .tor { display: grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); gap: 10px; }
  .tor div { overflow: hidden; border-radius: 8px; }
  .tor img { display: block; width: 100%; aspect-ratio: 4 / 3; object-fit: cover; transition: transform 0.3s; }
  .tor div:hover img { transform: scale(1.05); }
  video { display: block; width: 100%; height: auto; aspect-ratio: 16 / 9; border-radius: 10px; background: #000; margin-top: 20px; }
</style>
<header class="banner">Galereya</header>
<div class="konteyner">
  <div class="tor">
    <div><img src="/static/img/frontend/manzara.svg" alt="Tog'" width="400" height="250"></div>
    <div><img src="/static/img/frontend/mushuk.svg" alt="Mushuk" width="300" height="300"></div>
    <div><img src="/static/img/frontend/olma.svg" alt="Olma" width="300" height="300"></div>
    <div><img src="/static/img/frontend/avatar.svg" alt="Profil" width="300" height="300"></div>
    <div><img src="/static/img/frontend/manzara.svg" alt="Vodiy" width="400" height="250"></div>
  </div>
  <video controls muted playsinline>
    <source src="https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.mp4" type="video/mp4">
    Brauzeringiz videoni qo'llamaydi.
  </video>
</div>
```
