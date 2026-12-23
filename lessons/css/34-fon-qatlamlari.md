---
title: Murakkab fonlar — bir nechta fon, background-size, origin va clip
part: advanced
summary: Bir elementda bir nechta fon rasmi (vergul bilan, birinchisi ustda); background-size — px, %, auto, contain, cover; background-origin — rasm qayerdan boshlanadi (border-box, padding-box, content-box); background-clip — fon qayergacha bo'yaladi; matnni gradient bilan bo'yash (background-clip: text)
minutes: 25
w3s: css3_backgrounds css3_background_size css3_background_origin css3_background_clip
---

4-darsda bitta fon rasmi bilan ishlagan edik. Aslida bitta elementga bir nechta fon rasmini qatlam-qatlam qilib berish, rasm o'lchamini aniq boshqarish va fon elementning qaysi qismini bo'yashini tanlash mumkin. Bu imkoniyatlar ortiqcha HTML elementlarsiz murakkab ko'rinishlar yasashga yordam beradi.

## Qoidalar

1. Bir nechta fon vergul bilan yoziladi: `background-image: url(a.svg), url(b.svg);`. **Birinchisi eng ustda**, oxirgisi eng ostda turadi.
2. Har fon uchun `background-position`, `background-repeat`, `background-size` ham vergul bilan, o'sha tartibda beriladi. Fon rangi faqat bitta va u eng ostki qatlam.
3. `background-size: 100px 60px` — eni va bo'yi; `50%` — elementga nisbatan; `auto` — rasmning o'z o'lchami.
4. `contain` — rasm **butunligicha** sig'adi (bo'sh joy qolishi mumkin); `cover` — rasm elementni **to'liq qoplaydi** (rasmning bir qismi kesilishi mumkin).
5. `background-origin` — rasm sanog'i qayerdan boshlanadi: `padding-box` (standart), `border-box`, `content-box`.
6. `background-clip` — fon (rang ham) qayergacha bo'yaladi: `border-box` (standart, chegara ostigacha), `padding-box`, `content-box`.
7. `background-clip: text` + `color: transparent` — fon faqat matn harflari ichida ko'rinadi (gradientli matn).

## Bir nechta fon

```html
<style>
  .kop { height: 160px; border: 1px solid #cbd5e1; color: white; padding: 10px; font: bold 18px Arial;
         background-image: url("/static/img/frontend/olma.svg"), url("/static/img/frontend/manzara.svg");
         background-position: right 12px bottom 12px, center;
         background-repeat: no-repeat, no-repeat;
         background-size: 60px, cover; }
  .qisqa { height: 120px; margin-top: 10px;
           background: url("/static/img/frontend/olma.svg") left 10px center / 50px no-repeat,
                       url("/static/img/frontend/olma.svg") right 10px center / 50px no-repeat,
                       #fef3c7; }
</style>
<div class="kop">Ikki qatlam: ustda olma, ostda manzara</div>
<div class="qisqa"></div>
```

* birinchi blokda olma (ro'yxatda birinchi) manzara ustida turibdi;
* har xususiyatda ikki qiymat — birinchisi olmaga, ikkinchisi manzaraga tegishli;
* ikkinchi blok qisqa yozuvda: har qatlam vergul bilan, fon rangi (`#fef3c7`) — oxirida, eng ostda.

## background-size

```html
<style>
  .s { display: inline-block; width: 150px; height: 100px; margin: 6px; border: 2px solid #334155; vertical-align: top;
       background: #e2e8f0 url("/static/img/frontend/manzara.svg") no-repeat center; font: 11px Arial; color: #0f172a; }
</style>
<div class="s" style="background-size: auto;">auto — o'z o'lchami</div>
<div class="s" style="background-size: 80px 40px;">80px 40px</div>
<div class="s" style="background-size: 100% 100%;">100% 100% — cho'zildi</div>
<div class="s" style="background-size: contain;">contain</div>
<div class="s" style="background-size: cover;">cover</div>
```

* `100% 100%` — rasm blok o'lchamiga majburan cho'zildi, nisbati buzildi;
* `contain` — rasm butunligicha ko'rinadi, yon tomonlarda kulrang bo'sh joy qoldi;
* `cover` — blok to'liq qoplandi, rasmning chetlari kesildi. Katta fon rasmlari uchun deyarli doim `cover` ishlatiladi.

## background-origin va background-clip

```html
<style>
  .o { display: inline-block; width: 150px; height: 90px; margin: 6px; padding: 18px; border: 10px dashed rgba(15, 23, 42, 0.5);
       background: #fde68a url("/static/img/frontend/olma.svg") no-repeat left top / 36px; font: 11px Arial; vertical-align: top; }
</style>
<div class="o" style="background-origin: border-box;">origin: border-box</div>
<div class="o" style="background-origin: padding-box;">origin: padding-box</div>
<div class="o" style="background-origin: content-box;">origin: content-box</div>
<br>
<div class="o" style="background-clip: border-box;">clip: border-box</div>
<div class="o" style="background-clip: padding-box;">clip: padding-box</div>
<div class="o" style="background-clip: content-box;">clip: content-box</div>
```

* **origin** — olma rasmi qayerdan boshlanadi: chegaraning chetidan, padding chetidan yoki kontent chetidan;
* **clip** — sariq fon qayergacha bo'yaladi: shtrix chegara ostigacha, faqat padding ichida yoki faqat kontent qismida;
* origin faqat rasm joyiga ta'sir qiladi, clip esa rangga ham.

### Gradientli matn

```html
<style>
  .gm { font: 900 44px Arial; margin: 0;
        background: linear-gradient(90deg, #f97316, #db2777, #7c3aed);
        -webkit-background-clip: text; background-clip: text; color: transparent; }
  .rm { font: 900 44px Arial; margin: 0;
        background: url("/static/img/frontend/manzara.svg") center / cover;
        -webkit-background-clip: text; background-clip: text; color: transparent; }
</style>
<h2 class="gm">Gradient matn</h2>
<h2 class="rm">RASMLI MATN</h2>
```

* fon matn harflari shaklida kesildi, matn rangi shaffof qilingani uchun fon harflar orqali ko'rinmoqda;
* `-webkit-background-clip` — ba'zi brauzerlar uchun qo'shimcha yozuv (prefiks);
* qalin va katta shrift tanlang — ingichka harflarda effekt sezilmaydi.

## Nima qilish kerak

1. Bannerlar uchun fon rasmini `background-size: cover` va `background-position: center` bilan bering.
2. Logotip yoki rasm butun ko'rinishi kerak bo'lsa — `contain`.
3. Bezak elementlarini (burchakdagi belgi, naqsh) HTML'ga qo'shish o'rniga qo'shimcha fon qatlami sifatida yozing.
4. Chegara ostiga fon rangi tushmasligi kerak bo'lsa (shaffof chegarada) — `background-clip: padding-box`.
5. Gradient matnni faqat sarlavhalarda ishlating va kontrastni tekshiring.

## O'zingizni tekshiring

```quiz
? `background-image: url(a.svg), url(b.svg);` — qaysi rasm ustda?
+ a.svg
- b.svg
- Ikkalasi aralashadi
- Oxirgi yozilgani

? Rasm elementni to'liq qoplab, kerak bo'lsa kesilishi uchun?
- `contain`
+ `cover`
- `auto`
- `100%`

? Rasm butunligicha ko'rinishi uchun (bo'sh joy qolsa ham)?
+ `contain`
- `cover`
- `stretch`
- `fill`

? Fon rangi chegara ostiga o'tmasligi uchun?
- `background-origin: padding-box;`
+ `background-clip: padding-box;`
- `background-size: padding;`
- `border-clip: inside;`

? Gradientli matn uchun nima kerak?
- `color: gradient;`
- `text-gradient: ...;`
+ `background: linear-gradient(...)`, `background-clip: text` va `color: transparent`
- `font-color: linear-gradient(...)`
```

## Topshiriqlar

### 1. Cover banner · Oson

Balandligi 180px banner yasang: fon `manzara.svg`, `cover`, markazda, takrorlanmaydi. Ustida oq matn.

```solution html
<style>
  .banner { height: 180px; background: url("/static/img/frontend/manzara.svg") center / cover no-repeat; color: white; padding: 16px; font: bold 22px Arial; }
</style>
<div class="banner">Tog'larga sayohat</div>
```

### 2. Contain logotip · Oson

200×100px blokda `olma.svg` rasmini `contain` bilan markazda, takrorlanmasdan ko'rsating. Fon rangi `#f1f5f9`, chegara 1px.

```solution html
<style>
  .logo { width: 200px; height: 100px; border: 1px solid #cbd5e1; background: #f1f5f9 url("/static/img/frontend/olma.svg") center / contain no-repeat; }
</style>
<div class="logo" role="img" aria-label="Olma logotipi"></div>
```

### 3. Ikki burchakda belgi · O'rtacha

Bitta blokka uchta fon qatlami bering: chap yuqori burchakda 40px olma, o'ng pastki burchakda 40px olma va ostida `manzara.svg` (`cover`). Hammasi bitta `background` qisqa yozuvida.

```solution html
<style>
  .uch { height: 170px;
         background: url("/static/img/frontend/olma.svg") left 10px top 10px / 40px no-repeat,
                     url("/static/img/frontend/olma.svg") right 10px bottom 10px / 40px no-repeat,
                     url("/static/img/frontend/manzara.svg") center / cover no-repeat; }
</style>
<div class="uch"></div>
```

### 4. Shaffof chegarali karta · O'rtacha

Kartaga 10px li yarim shaffof oq chegara (`rgba(255, 255, 255, 0.5)`) bering va uni rangli (`#7c3aed`) sahifa fonida qo'ying. Karta foni oq bo'lsa ham, chegara ostiga tushmasligi uchun `background-clip: padding-box` ishlating.

```solution html
<style>
  .fon { background: #7c3aed; padding: 20px; }
  .karta { background: white; border: 10px solid rgba(255, 255, 255, 0.5); background-clip: padding-box; padding: 14px; border-radius: 12px; }
</style>
<div class="fon">
  <div class="karta">Chegara orqali binafsha fon ko'rinmoqda.</div>
</div>
```

### 5. Gradient sarlavhali bo'lim · Qiyin

Bo'lim yasang: foni `manzara.svg` (`cover`) ustida yarim shaffof qora qatlam — buni ikki fon qatlami bilan qiling (birinchisi `linear-gradient(rgba(0,0,0,0.5), rgba(0,0,0,0.5))`, ikkinchisi rasm). Ichida gradientli matnli katta sarlavha (`background-clip: text`, sariqdan to'q sariqqa) va oq izoh.

```solution html
<style>
  .bolim {
    padding: 40px 20px;
    text-align: center;
    background: linear-gradient(rgba(0, 0, 0, 0.5), rgba(0, 0, 0, 0.5)),
                url("/static/img/frontend/manzara.svg") center / cover no-repeat;
    font-family: Arial;
  }
  .bolim h2 {
    margin: 0;
    font-size: 40px;
    font-weight: 900;
    background: linear-gradient(90deg, #fde047, #f97316);
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
  }
  .bolim p { color: white; margin: 8px 0 0; }
</style>
<section class="bolim">
  <h2>Yozgi lager</h2>
  <p>Iyul oyida, tog'lar bag'rida</p>
</section>
```
