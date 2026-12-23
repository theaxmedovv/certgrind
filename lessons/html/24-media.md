---
title: Video, audio va YouTube
part: media
summary: Media nima, video va audio formatlari; video tegi — controls, width, height, autoplay, muted, loop, poster, source; subtitr — track va WebVTT; audio tegi; YouTube videosini iframe bilan joylash
minutes: 30
w3s: html_media html5_video html5_video_captions html5_audio html_youtube
---

Media — ovoz, video, animatsiya. HTML5 da video va audio qo'shimcha dasturlarsiz, to'g'ridan-to'g'ri brauzerda ijro etiladi: `<video>` va `<audio>` teglari bilan.

## Qoidalar

1. Video — `<video>`, audio — `<audio>`. Ikkalasida ham `controls` bo'lsin: ijro, pauza va ovoz tugmalari shundan chiqadi.
2. Fayllar `<source>` bilan beriladi. Bir nechta `<source>` bo'lsa, brauzer birinchi qo'llay oladiganini oladi.
3. Teglar orasidagi matn faqat brauzer video yoki audioni qo'llamasa ko'rinadi.
4. Brauzerlar ovozli videoni o'zi boshlashga (`autoplay`) ruxsat bermaydi. O'zi boshlanishi kerak bo'lsa, `autoplay muted` yozing.
5. Videoga `width` va `height` bering — sahifa yuklanayotganda u joy egallab turadi.
6. YouTube videosi `<iframe>` bilan joylanadi: manzil `https://www.youtube.com/embed/VIDEO_ID`.

## Formatlar

| Video formati | Izoh |
|---|---|
| **MP4** | Hamma brauzerlar qo'llaydi — eng ko'p ishlatiladi |
| WebM | Ochiq format, kichik hajm |
| Ogg | Ochiq format |

| Audio formati | Izoh |
|---|---|
| **MP3** | Hamma brauzerlar qo'llaydi |
| WAV | Siqilmagan, hajmi katta |
| Ogg | Ochiq format |

Eski formatlar (AVI, WMV, Flash) brauzerda to'g'ridan-to'g'ri ochilmaydi.

## video tegi

Quyidagi misollardagi video va audio fayllari internetdan olinadi (MDN saytining bepul namunalari). Internet bo'lmasa, pleyer bo'sh ko'rinadi.

```html
<video width="320" height="240" controls>
  <source src="https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.webm" type="video/webm">
  <source src="https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.mp4" type="video/mp4">
  Brauzeringiz video tegini qo'llamaydi.
</video>
```

* `controls` — boshqaruv tugmalari;
* `width`, `height` — o'lcham;
* `<source>` — fayl manzili va turi (`type`). Brauzer birinchi mos faylni ijro etadi;
* oxirgi matn — video ko'rsatilmasa chiqadi.

### video atributlari

| Atribut | Nima qiladi |
|---|---|
| `controls` | Boshqaruv tugmalarini ko'rsatadi |
| `autoplay` | Sahifa ochilganda o'zi boshlanadi (faqat `muted` bilan) |
| `muted` | Ovozsiz |
| `loop` | Tugagach qaytadan boshlanadi |
| `poster` | Video boshlanguncha ko'rinadigan rasm |
| `preload` | Oldindan yuklash: `auto`, `metadata`, `none` |

```html
<video width="320" height="240" autoplay muted loop poster="/static/img/frontend/manzara.svg">
  <source src="https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.mp4" type="video/mp4">
  Brauzeringiz video tegini qo'llamaydi.
</video>
<p>Bu video ovozsiz, o'zi boshlanadi va takrorlanadi.</p>
```

Video moslashuvchan bo'lishi uchun uni CSS bilan konteyner kengligiga moslang:

```html
<video controls style="width: 100%; height: auto;" poster="/static/img/frontend/manzara.svg">
  <source src="https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.mp4" type="video/mp4">
  Brauzeringiz video tegini qo'llamaydi.
</video>
```

## Subtitrlar: track

Subtitr (taglavha) `<track>` tegi bilan `<video>` ichiga qo'shiladi. Subtitr fayli **WebVTT** formatida (`.vtt`) bo'ladi:

```htm
<video controls width="320">
  <source src="gul.mp4" type="video/mp4">
  <track src="gul-uz.vtt" kind="subtitles" srclang="uz" label="O'zbekcha" default>
  <track src="gul-en.vtt" kind="subtitles" srclang="en" label="English">
</video>
```

* `kind="subtitles"` — subtitr; boshqa qiymatlar: `captions` (eshitish qobiliyati past foydalanuvchilar uchun, tovushlar tavsifi bilan), `descriptions`, `chapters`;
* `srclang` — subtitr tili, `label` — menyuda ko'rinadigan nomi;
* `default` — boshidan yoqilgan subtitr.

`gul-uz.vtt` fayli oddiy matn fayli:

```text
WEBVTT

00:00:00.000 --> 00:00:02.500
Bu — bahorda ochilgan gul.

00:00:02.500 --> 00:00:05.000
Uning gulbarglari asta ochilmoqda.
```

Har bir yozuv: boshlanish va tugash vaqti (`soat:daqiqa:soniya.millisoniya`), keyin matn, keyin bo'sh qator.

Subtitr fayli video bilan bir saytda bo'lishi kerak (boshqa saytdan olinsa, server ruxsat bermasa ishlamaydi).

## audio tegi

```html
<audio controls>
  <source src="https://interactive-examples.mdn.mozilla.net/media/cc0-audio/t-rex-roar.mp3" type="audio/mpeg">
  Brauzeringiz audio tegini qo'llamaydi.
</audio>
```

* `type="audio/mpeg"` — MP3, `audio/ogg` — Ogg, `audio/wav` — WAV;
* `autoplay`, `muted`, `loop` — video bilan bir xil ishlaydi.

## YouTube videosini joylash

O'z videongizni saytga yuklash o'rniga uni YouTube'ga qo'yib, sahifaga joylash mumkin. Buning uchun:

1. YouTube'da videoni oching va uning **ID** sini toping: `https://www.youtube.com/watch?v=VIDEO_ID` manzilidagi `v=` dan keyingi qism.
2. Sahifaga `<iframe>` qo'ying, `src` da `https://www.youtube.com/embed/VIDEO_ID` yozing.
3. `width` va `height` bering.

YouTube'da videoning ostidagi **Ulashish → Joylashtirish** (Share → Embed) tugmasi tayyor kodni beradi.

```htm
<iframe width="420" height="315"
        src="https://www.youtube.com/embed/VIDEO_ID"
        title="Video nomi"
        allowfullscreen>
</iframe>
```

Manzil oxiriga sozlamalar qo'shiladi (`?` dan keyin, bir nechtasi `&` bilan):

| Sozlama | Ma'nosi |
|---|---|
| `autoplay=1&mute=1` | O'zi va ovozsiz boshlanadi |
| `loop=1&playlist=VIDEO_ID` | Takrorlanadi (`playlist` ham kerak) |
| `controls=0` | Boshqaruv tugmalarisiz |
| `start=60` | 60-soniyadan boshlanadi |

```htm
<iframe width="420" height="315"
        src="https://www.youtube.com/embed/VIDEO_ID?autoplay=1&mute=1&start=60"
        title="Video nomi">
</iframe>
```

`VIDEO_ID` o'rniga haqiqiy video ID sini yozing.

## Nima qilish kerak

1. Telefoningiz bilan qisqa video oling (5–10 soniya) va uni MP4 formatida saytingizning `media` papkasiga qo'ying.
2. Uni `<video controls>` bilan sahifaga qo'ying va `poster` rasm bering.
3. Videoga ikki-uch qatorli `.vtt` subtitr faylini yozing va `<track>` bilan ulang.
4. Biror audio faylni (masalan, maktab qo'shig'i) `<audio controls>` bilan qo'ying.
5. YouTube'dan o'quv videosini tanlab, **Ulashish → Joylashtirish** kodi bilan sahifaga qo'ying.

## O'zingizni tekshiring

```quiz
? Video boshqaruv tugmalari chiqishi uchun qaysi atribut?
+ `controls`
- `buttons`
- `play`
- `player`

? Hamma brauzerlar qo'llaydigan video formati qaysi?
- AVI
+ MP4
- WMV
- FLV

? Video o'zi boshlanishi uchun nima yozish kerak?
- Faqat `autoplay`
+ `autoplay muted`
- `start="0"`
- `play="auto"`

? Video boshlanguncha ko'rinadigan rasm qaysi atributda?
- `image`
- `src`
+ `poster`
- `cover`

? Subtitr qaysi teg bilan qo'shiladi?
- `<caption>`
- `<subtitle>`
+ `<track>`
- `<source>`

? YouTube videosi qaysi teg bilan joylanadi?
- `<video>`
+ `<iframe>`
- `<embed-youtube>`
- `<audio>`
```

## Topshiriqlar

### 1. Oddiy video · Oson

Video qo'ying: kengligi 400, boshqaruv tugmalari bilan, MP4 fayl `https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.mp4`, video ko'rinmasa chiqadigan matn bilan.

```solution html
<video width="400" controls>
  <source src="https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.mp4" type="video/mp4">
  Brauzeringiz videoni ko'rsata olmaydi.
</video>
```

### 2. Audio · Oson

Audio pleyer qo'ying: `https://interactive-examples.mdn.mozilla.net/media/cc0-audio/t-rex-roar.mp3`, boshqaruv tugmalari bilan va takrorlanadigan (`loop`). Ustiga «Dinozavr ovozi» sarlavhasini yozing.

```solution html
<h3>Dinozavr ovozi</h3>
<audio controls loop>
  <source src="https://interactive-examples.mdn.mozilla.net/media/cc0-audio/t-rex-roar.mp3" type="audio/mpeg">
  Brauzeringiz audioni qo'llamaydi.
</audio>
```

### 3. Fon video · O'rtacha

Banner uchun video yozing: o'zi boshlanadi, ovozsiz, takrorlanadi, boshqaruv tugmalarisiz, kengligi 100%, `poster` — `manzara.svg`. Ikkita `<source>`: avval WebM (`flower.webm`), keyin MP4 (`flower.mp4`), ikkalasi ham MDN namunalaridan.

```solution html
<video autoplay muted loop poster="/static/img/frontend/manzara.svg" style="width: 100%; height: auto;">
  <source src="https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.webm" type="video/webm">
  <source src="https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.mp4" type="video/mp4">
</video>
```

### 4. Subtitr fayli · O'rtacha

Uch yozuvli WebVTT subtitr yozing: 0–3, 3–6 va 6–9 soniyalar. Keyin uni (`dars-uz.vtt`) va inglizcha variantini (`dars-en.vtt`) videoga ulaydigan kodni yozing — o'zbekchasi boshidan yoqilgan bo'lsin.

```solution text
WEBVTT

00:00:00.000 --> 00:00:03.000
Salom! Bugun HTML'ni o'rganamiz.

00:00:03.000 --> 00:00:06.000
Avval sarlavha yozamiz.

00:00:06.000 --> 00:00:09.000
Keyin paragraf qo'shamiz.

<video controls width="400">
  <source src="dars.mp4" type="video/mp4">
  <track src="dars-uz.vtt" kind="subtitles" srclang="uz" label="O'zbekcha" default>
  <track src="dars-en.vtt" kind="subtitles" srclang="en" label="English">
</video>
```

### 5. Media sahifa · Qiyin

«Tabiat» sahifasini yozing:

* `h1` sarlavha;
* `<figure>` ichida video (boshqaruv tugmalari, `poster`, moslashuvchan kenglik, ikkita `<source>`) va `<figcaption>`;
* `h2` «Tovushlar» va audio pleyer;
* `h2` «YouTube'da» va YouTube iframe kodi izoh ichida (`<!-- -->`), chunki `VIDEO_ID` haqiqiy emas;
* hamma media elementlarida qo'llanmasa chiqadigan matn.

```solution html
<h1>Tabiat</h1>
<figure>
  <video controls poster="/static/img/frontend/manzara.svg" style="width: 100%; height: auto;">
    <source src="https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.webm" type="video/webm">
    <source src="https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.mp4" type="video/mp4">
    Brauzeringiz videoni ko'rsata olmaydi.
  </video>
  <figcaption>Gul ochilishi.</figcaption>
</figure>
<h2>Tovushlar</h2>
<audio controls>
  <source src="https://interactive-examples.mdn.mozilla.net/media/cc0-audio/t-rex-roar.mp3" type="audio/mpeg">
  Brauzeringiz audioni qo'llamaydi.
</audio>
<h2>YouTube'da</h2>
<!--
<iframe width="420" height="315" src="https://www.youtube.com/embed/VIDEO_ID" title="Tabiat haqida video" allowfullscreen></iframe>
-->
<p>Bu yerga YouTube videosi joylanadi.</p>
```
