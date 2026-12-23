---
title: class va id atributlari
part: tuzilma
summary: class — bir nechta elementga bir xil uslub; bir elementda bir nechta class; id — bitta elementning yagona nomi; class va id farqi; id bilan xatcho'p
minutes: 25
w3s: html_classes html_id
---

`class` va `id` atributlari elementga nom beradi. CSS shu nom orqali elementni topib, uslub beradi. `class` bir nechta elementda takrorlanadi, `id` esa sahifada faqat bitta elementda bo'ladi.

## Qoidalar

1. `class="nomi"` — elementni guruhga qo'shadi. Bir xil class'ni istalgancha elementga berish mumkin.
2. CSS'da class nuqta bilan yoziladi: `.nomi { ... }`.
3. Bitta elementga bir nechta class probel bilan beriladi: `class="karta muhim"`.
4. `id="nomi"` — elementning yagona nomi. Bir sahifada ikkita element bir xil `id` ga ega bo'lmasligi kerak.
5. CSS'da id panjara bilan yoziladi: `#nomi { ... }`.
6. Nom harfdan boshlansin, ichida probel bo'lmasin; katta-kichik harf farq qiladi (`Karta` va `karta` — har xil nom).

## class atributi

```html
<style>
  .shahar {
    background-color: tomato;
    color: white;
    border: 2px solid black;
    margin: 10px 0;
    padding: 10px;
  }
</style>
<div class="shahar">
  <h2>Toshkent</h2>
  <p>O'zbekiston poytaxti.</p>
</div>
<div class="shahar">
  <h2>Samarqand</h2>
  <p>Qadimiy shahar.</p>
</div>
<div>
  <h2>Buxoro</h2>
  <p>Bu div'da class yo'q — uslub berilmadi.</p>
</div>
```

Bu yerda `.shahar` qoidasi `class="shahar"` bo'lgan ikkala div'ga ham qo'llandi. Uchinchi div'da class yo'q, shuning uchun u oddiy ko'rinadi.

### Turli elementlarda bitta class

Class istalgan elementga beriladi — div, paragraf, span:

```html
<style>
  .belgi { color: #b91c1c; font-weight: bold; }
</style>
<h2 class="belgi">Sarlavha</h2>
<p>Paragraf ichidagi <span class="belgi">muhim so'z</span>.</p>
<p class="belgi">Butun paragraf.</p>
```

### Bir nechta class

```html
<style>
  .karta { padding: 12px; border: 1px solid #94a3b8; margin-bottom: 8px; }
  .muhim { background-color: #fee2e2; border-color: #dc2626; }
  .markaz { text-align: center; }
</style>
<div class="karta">Oddiy karta.</div>
<div class="karta muhim">Muhim karta — ikki class.</div>
<div class="karta muhim markaz">Uch class: karta, muhim, markaz.</div>
```

Elementga hamma class'larning uslublari birga qo'llanadi. Ikki class bir xil xususiyatni o'zgartirsa (bu yerda `border-color`), CSS'da keyinroq yozilgani ustun turadi.

## id atributi

`id` bitta elementni ajratib ko'rsatadi:

```html
<style>
  #bosh-sarlavha {
    background-color: lightblue;
    color: black;
    padding: 30px;
    text-align: center;
  }
</style>
<h1 id="bosh-sarlavha">Mening sahifam</h1>
<p>Bu sahifada faqat bitta element shu id ga ega.</p>
```

## class va id farqi

| | class | id |
|---|---|---|
| Nechta elementda | Ko'p elementda | Faqat bitta elementda |
| Bir elementda nechta | Bir nechta (probel bilan) | Bitta |
| CSS'da | `.nomi` | `#nomi` |
| Havolada | — | `href="#nomi"` (xatcho'p) |

```html
<style>
  #yagona { color: blue; }
  .guruh { color: green; }
</style>
<h2 id="yagona">id — bitta element</h2>
<p class="guruh">class — birinchi element</p>
<p class="guruh">class — ikkinchi element</p>
```

Agar elementda ham id, ham class bo'lsa va ular bir xil xususiyatni o'zgartirsa, **id ustun turadi** — u aniqroq selektor (CSS kursida «aniqlik» mavzusi).

### id bilan xatcho'p

8-darsda ko'rgandek, `id` havolaning manzili bo'lishi mumkin:

```html
<p><a href="#xulosa">Xulosaga o'tish</a></p>
<h2>Kirish</h2>
<p>Uzun matn...</p>
<h2 id="xulosa">Xulosa</h2>
<p>Siz xulosa qismidasiz.</p>
```

JavaScript ham elementni ko'pincha `id` orqali topadi: `document.getElementById("xulosa")`. Bu JavaScript kursida o'rganiladi.

## Nima qilish kerak

1. Saytingizdagi kartochkalarga bir xil `class="karta"` bering va uslubni bitta `.karta` qoidasiga yozing.
2. Eng muhim kartochkaga qo'shimcha `muhim` class'ini qo'shing.
3. Sahifaning asosiy sarlavhasiga `id="bosh"` bering va uni `#bosh` bilan bezang.
4. Inline `style` atributlarini class'larga almashtiring.
5. Sahifadagi id'lar takrorlanmaganini tekshiring.

## O'zingizni tekshiring

```quiz
? CSS'da class qanday yoziladi?
+ `.nomi`
- `#nomi`
- `class:nomi`
- `*nomi`

? CSS'da id qanday yoziladi?
- `.nomi`
+ `#nomi`
- `id.nomi`
- `@nomi`

? Bitta elementga ikkita class qanday beriladi?
- `class="karta" class="muhim"`
+ `class="karta muhim"`
- `class="karta, muhim"`
- `class="karta+muhim"`

? Bir sahifada nechta element bir xil `id` ga ega bo'lishi mumkin?
+ Faqat bitta
- Ikkita
- Istalgancha
- Hech qancha

? Paragraf qaysi rangda ko'rinadi?
| <style>
|   #asosiy { color: blue; }
|   .matn { color: green; }
| </style>
| <p id="asosiy" class="matn">Salom</p>
- Yashil — class keyin yozilgan
+ Ko'k — id class'dan ustun
- Qora
- Ikki rangda
> id selektori class selektoridan aniqroq, shuning uchun u ustun turadi.

? `Karta` va `karta` class nomlari bir xilmi?
- Ha, katta-kichik harf farq qilmaydi
+ Yo'q, katta-kichik harf farq qiladi
- Faqat id'da bir xil
- Faqat Chrome'da bir xil
```

## Topshiriqlar

### 1. Ogohlantirish class'i · Oson

`.ogoh` class'i yozing: foni sariq (`#fef08a`), padding 10px, chap chegarasi 4px to'q sariq. Uni ikkita paragrafga bering.

```solution html
<style>
  .ogoh { background-color: #fef08a; padding: 10px; border-left: 4px solid orange; }
</style>
<p class="ogoh">Ertaga dars soat 8:00 da boshlanadi.</p>
<p class="ogoh">Darsliklarni olib kelishni unutmang.</p>
```

### 2. Yagona sarlavha · Oson

Sahifa sarlavhasiga `id="logo"` bering. `#logo` qoidasi: rang `#7c3aed`, o'lcham 40px, markazda.

```solution html
<style>
  #logo { color: #7c3aed; font-size: 40px; text-align: center; }
</style>
<h1 id="logo">Bilimdon</h1>
```

### 3. Inline'dan class'ga · O'rtacha

Quyidagi kodda bir xil uslub uch marta takrorlangan. Uni `.tugma` class'iga ko'chiring.

```html
<a href="#" style="background-color: #16a34a; color: white; padding: 8px 14px; text-decoration: none;">Kirish</a>
<a href="#" style="background-color: #16a34a; color: white; padding: 8px 14px; text-decoration: none;">Ro'yxatdan o'tish</a>
<a href="#" style="background-color: #16a34a; color: white; padding: 8px 14px; text-decoration: none;">Yordam</a>
```

```solution html
<style>
  .tugma { background-color: #16a34a; color: white; padding: 8px 14px; text-decoration: none; }
</style>
<a href="#" class="tugma">Kirish</a>
<a href="#" class="tugma">Ro'yxatdan o'tish</a>
<a href="#" class="tugma">Yordam</a>
```

### 4. Kombinatsiya · O'rtacha

`.karta` class'i (padding 12px, chegara 1px kulrang) va ikkita qo'shimcha class yozing: `.yashil` (fon `#dcfce7`) va `.qizil` (fon `#fee2e2`). Uchta karta yasang: oddiy, yashil va qizil.

```solution html
<style>
  .karta { padding: 12px; border: 1px solid gray; margin-bottom: 8px; }
  .yashil { background-color: #dcfce7; }
  .qizil { background-color: #fee2e2; }
</style>
<div class="karta">Oddiy karta</div>
<div class="karta yashil">Yashil karta: topshiriq bajarildi</div>
<div class="karta qizil">Qizil karta: muddat o'tdi</div>
```

### 5. Mahsulot sahifasi · Qiyin

Sahifa yozing:

* `id="sarlavha"` — sahifa sarlavhasi, markazda, foni `#1e293b`, matni oq, padding 20px;
* uchta mahsulot kartasi `class="mahsulot"`: chegara 1px `#cbd5e1`, padding 12px, margin-bottom 10px;
* bitta karta qo'shimcha `class="chegirma"` bilan: chegara rangi qizil, fon `#fff1f2`;
* har bir kartada narx `class="narx"` li `<span>` da, qalin va yashil;
* sahifa oxirida `id="sarlavha"` ga qaytish havolasi.

```solution html
<style>
  #sarlavha { text-align: center; background-color: #1e293b; color: white; padding: 20px; }
  .mahsulot { border: 1px solid #cbd5e1; padding: 12px; margin-bottom: 10px; }
  .chegirma { border-color: red; background-color: #fff1f2; }
  .narx { font-weight: bold; color: green; }
</style>
<h1 id="sarlavha">Maktab do'koni</h1>
<div class="mahsulot">Daftar — <span class="narx">5 000 so'm</span></div>
<div class="mahsulot chegirma">Ryukzak — <span class="narx">120 000 so'm</span> (chegirma)</div>
<div class="mahsulot">Ruchka — <span class="narx">2 000 so'm</span></div>
<p><a href="#sarlavha">Yuqoriga qaytish</a></p>
```
