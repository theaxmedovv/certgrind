---
title: Hamma uchun qulay sahifa
part: media
summary: Qulaylik (accessibility) nima; semantik HTML, alt, label; ARIA — role, aria-label, aria-labelledby, aria-describedby, aria-expanded, aria-live, aria-hidden; klaviatura bilan boshqarish va fokus; landmark hududlar; «asosiy mazmunga o'tish» havolasi; rang kontrasti
minutes: 35
w3s: html_accessibility html_accessibility_aria html_accessibility_keyboard html_accessibility_landmarks html_accessibility_skip_links html_accessibility_color_contrast
---

Qulay (accessible) sahifadan hamma foydalana oladi: ko'rish qobiliyati past va ekran o'qish dasturi bilan ishlaydigan odam, sichqonchasiz faqat klaviatura bilan ishlaydigan odam, rangni yaxshi ajratmaydigan odam, quyosh ostida telefondan o'qiyotgan odam. Bu darsda shunday sahifa yozish qoidalari o'rganiladi.

## Qoidalar

1. Avval to'g'ri HTML teg tanlang: tugma — `<button>`, havola — `<a href>`, sarlavha — `<h1>`–`<h6>`, menyu — `<nav>`. Ular qulaylikni o'zi beradi.
2. Har bir rasmda mazmunli `alt`; bezak rasmda bo'sh `alt=""`. Har bir forma maydonida `<label>`.
3. Sahifani faqat klaviatura bilan boshqarish mumkin bo'lsin: **Tab** bilan hamma tugma va havolaga o'tish, fokus ko'rinib turishi.
4. ARIA atributlari faqat HTML'ning o'zida mos teg yoki atribut bo'lmaganda ishlatiladi. Noto'g'ri ARIA umuman yo'qligidan yomon.
5. Matn va fon orasidagi kontrast yetarli bo'lsin: oddiy matn uchun kamida **4.5:1**, katta matn uchun **3:1**.
6. Ma'lumotni faqat rang bilan bermang: «qizil maydonlar noto'g'ri» o'rniga belgi yoki matn ham qo'shing.

## Qulaylikning asosi: semantik HTML

Ekran o'qish dasturi (Windows'da NVDA va Narrator, telefonda TalkBack va VoiceOver) sahifani ovoz chiqarib o'qiydi. U har bir element **nima** ekanini teglardan biladi:

```html
<!-- Yomon: ekran o'qish dasturi uchun bu oddiy matn -->
<div style="background: #2563eb; color: white; padding: 8px; width: 120px;">Yuborish</div>
<!-- Yaxshi: «Yuborish, tugma» deb o'qiladi, Tab bilan tanlanadi, Enter bilan bosiladi -->
<button type="button">Yuborish</button>
```

Asosiy talablar:

| Talab | Qanday |
|---|---|
| Sahifa tili | `<html lang="uz">` |
| Sarlavhalar tartibi | Bitta `<h1>`, keyin `<h2>`, `<h3>` — darajalar sakramasin |
| Rasm tavsifi | `alt="Mushuk derazada o'tiribdi"`; bezak rasm — `alt=""` |
| Forma maydonlari | Har birida `<label for="...">` |
| Havola matni | «Bu yerni bosing» emas, «Dars jadvalini yuklab olish» |
| Jadval | `<th>` va `<caption>` |

## ARIA

ARIA (Accessible Rich Internet Applications) — ekran o'qish dasturiga qo'shimcha ma'lumot beradigan atributlar. Ular sahifa ko'rinishini o'zgartirmaydi.

| Atribut | Nima qiladi |
|---|---|
| `role` | Element vazifasi: `role="alert"`, `role="dialog"` |
| `aria-label` | Ko'rinadigan matni yo'q elementning nomi |
| `aria-labelledby` | Nomni boshqa elementdan olish (`id` orqali) |
| `aria-describedby` | Qo'shimcha izohni boshqa elementdan olish |
| `aria-expanded` | Ochiladigan blok ochiqmi: `true` / `false` |
| `aria-current` | Joriy sahifa yoki band: `aria-current="page"` |
| `aria-live` | O'zgargan matnni darhol o'qish: `polite` / `assertive` |
| `aria-hidden` | Elementni ekran o'qish dasturidan yashirish |

```html
<button type="button" aria-label="Qidirish">🔍</button>
<button type="button" aria-label="Menyuni yopish">✕</button>

<h2 id="aloqa-sarlavha">Aloqa</h2>
<form aria-labelledby="aloqa-sarlavha">
  <label for="parol">Parol:</label>
  <input type="password" id="parol" name="parol" aria-describedby="parol-izoh">
  <p id="parol-izoh">Kamida 8 belgi, bitta raqam bilan.</p>
</form>

<nav aria-label="Asosiy menyu">
  <a href="#" aria-current="page">Bosh sahifa</a> |
  <a href="#">Darslar</a>
</nav>
<p><span aria-hidden="true">⭐</span> Bezak belgi o'qilmaydi.</p>
```

* `aria-label="Qidirish"` — tugmada faqat belgi bor, ekran o'qish dasturi «Qidirish, tugma» deydi;
* `aria-describedby` — maydon tanlanganda izoh ham o'qiladi;
* `aria-current="page"` — joriy sahifa havolasi;
* `aria-hidden="true"` — bezak belgi o'qilmaydi.

### O'zgaruvchan xabarlar: aria-live

Sahifada matn o'zgarsa (masalan, «Saqlandi» xabari), ekran o'qish dasturi buni sezmasligi mumkin. `aria-live` yoki `role="alert"` bilan u xabarni o'qiydi:

```html
<div role="alert" style="background: #fee2e2; color: #991b1b; padding: 8px;">Xato: email noto'g'ri yozilgan.</div>
<p aria-live="polite">Saqlash holati: o'zgarishlar saqlandi.</p>
```

* `role="alert"` — muhim xabar, darhol o'qiladi;
* `aria-live="polite"` — foydalanuvchi joriy gapni tinglab bo'lgach o'qiladi.

## Klaviatura bilan boshqarish

Ko'p foydalanuvchilar sichqonchasiz ishlaydi:

| Tugma | Nima qiladi |
|---|---|
| **Tab** | Keyingi havola, tugma yoki maydon |
| **Shift+Tab** | Oldingisi |
| **Enter** | Havolani ochish, tugmani bosish |
| **Space** | Tugmani bosish, checkbox'ni belgilash |
| Strelkalar | Radio tugmalar, `select` variantlari |
| **Esc** | Oynani (dialog) yopish |

Talablar:

* fokus (qaysi element tanlangani) **ko'rinib tursin**. `outline: none` yozsangiz, o'rniga boshqa fokus uslubi bering;
* Tab tartibi sahifa tartibiga mos bo'lsin — buning uchun elementlarni kodda to'g'ri tartibda yozing, musbat `tabindex` ishlatmang;
* bosiladigan narsa `<button>` yoki `<a href>` bo'lsin — `<div>` Tab bilan tanlanmaydi.

```html
<style>
  .kb a, .kb button { padding: 6px 10px; }
  .kb a:focus-visible, .kb button:focus-visible {
    outline: 3px solid #f59e0b;
    outline-offset: 2px;
  }
</style>
<div class="kb">
  <p>Natija oynasini bosing va <b>Tab</b> ni bosing — fokus sariq ramka bilan ko'rinadi:</p>
  <a href="#">Birinchi havola</a>
  <button type="button">Tugma</button>
  <a href="#">Ikkinchi havola</a>
</div>
```

`:focus-visible` — fokus klaviatura bilan kelganda ishlaydi (sichqoncha bosilganda ramka chiqmaydi).

## Landmark hududlar

Ekran o'qish dasturi foydalanuvchisi sahifa hududlari ro'yxatini ochib, kerakli joyga sakray oladi. Hududlar semantik teglardan olinadi:

| Teg | Hudud (role) |
|---|---|
| `<header>` (sahifa boshida) | `banner` |
| `<nav>` | `navigation` |
| `<main>` | `main` |
| `<aside>` | `complementary` |
| `<footer>` (sahifa oxirida) | `contentinfo` |
| `<form>` (nomi bilan) | `form` |
| `<section>` (nomi bilan) | `region` |
| `<input type="search">` atrofidagi `<search>` yoki `role="search"` | `search` |

Bir xil hudud ikki marta bo'lsa (masalan, ikkita `<nav>`), ularga `aria-label` bilan har xil nom bering:

```html
<header>
  <h1>Bilimdon</h1>
  <nav aria-label="Asosiy menyu"><a href="#">Bosh sahifa</a> | <a href="#">Darslar</a></nav>
</header>
<main>
  <h2>HTML darslari</h2>
  <p>Asosiy mazmun.</p>
</main>
<footer>
  <nav aria-label="Pastki menyu"><a href="#">Aloqa</a> | <a href="#">Qoidalar</a></nav>
</footer>
```

## «Asosiy mazmunga o'tish» havolasi

Har bir sahifada menyu bir xil. Klaviatura bilan ishlaydigan foydalanuvchi har safar menyudagi 10–20 ta havoladan Tab bilan o'tmasligi uchun sahifa boshiga **skip link** qo'yiladi. U yashirin, faqat Tab bosilganda ko'rinadi:

```html
<style>
  .skip {
    position: absolute;
    left: -9999px;
  }
  .skip:focus {
    left: 10px;
    top: 10px;
    background: #111827;
    color: white;
    padding: 8px 12px;
  }
</style>
<a class="skip" href="#asosiy">Asosiy mazmunga o'tish</a>
<nav><a href="#">Bosh sahifa</a> | <a href="#">Darslar</a> | <a href="#">Testlar</a> | <a href="#">Aloqa</a></nav>
<main id="asosiy" tabindex="-1">
  <h2>Asosiy mazmun</h2>
  <p>Natija oynasini bosing va <b>Tab</b> ni bosing: avval yashirin havola chiqadi, <b>Enter</b> — shu yerga o'tadi.</p>
</main>
```

* `.skip` ekrandan tashqariga surilgan, lekin ekran o'qish dasturi va Tab uni ko'radi (`display: none` yozilsa, Tab ham o'tolmaydi);
* `.skip:focus` — Tab bilan tanlanganda ekranga chiqadi;
* `tabindex="-1"` — `<main>` ga fokus o'tishi uchun.

## Rang kontrasti

Kontrast — matn va fon yorqinligi farqi. Past kontrastli matnni o'qish qiyin, ayniqsa ko'rish qobiliyati past odamlar va quyosh ostidagi telefon uchun.

| Matn | Eng kam kontrast (WCAG AA) |
|---|---|
| Oddiy matn | 4.5 : 1 |
| Katta matn (24px yoki 19px qalin) | 3 : 1 |
| Belgilar, maydon chegaralari | 3 : 1 |

```html
<p style="background: white; color: #d1d5db; padding: 6px;">Yomon: oq fonda och kulrang (1.5:1)</p>
<p style="background: white; color: #6b7280; padding: 6px;">Yetarli: oq fonda o'rtacha kulrang (4.8:1)</p>
<p style="background: white; color: #111827; padding: 6px;">Yaxshi: oq fonda deyarli qora (17:1)</p>
<p style="background: #2563eb; color: white; padding: 6px;">Ko'k fonda oq matn (5.2:1)</p>
<p style="background: #facc15; color: white; padding: 6px;">Yomon: sariq fonda oq matn (1.5:1)</p>
```

Kontrastni tekshirish: brauzerda **F12** → elementni tanlang → `color` qiymati yonidagi rang kvadratchasini bosing — u yerda kontrast nisbati ko'rsatiladi.

Faqat rangga tayanmang:

```html
<style>
  .xato { border: 2px solid #dc2626; }
  .xato-matn { color: #b91c1c; }
</style>
<label for="e1">Email:</label>
<input type="email" id="e1" class="xato" value="aziza@" aria-describedby="e1-xato">
<p id="e1-xato" class="xato-matn">⚠ Email to'liq emas: @ dan keyin domen yozing.</p>
```

Bu yerda xato qizil chegara bilan **va** belgi hamda matn bilan ko'rsatilgan.

## Nima qilish kerak

1. Saytingizdagi hamma rasmlarning `alt` matnini tekshiring: mazmunli rasmlarga tavsif, bezaklarga `alt=""`.
2. Sahifani sichqonchasiz, faqat **Tab**, **Enter** va **Space** bilan aylanib chiqing. Fokus ko'rinmaydigan joylarga `:focus-visible` uslubi bering.
3. Sahifa boshiga «Asosiy mazmunga o'tish» havolasini qo'shing.
4. Faqat belgidan iborat tugmalarga `aria-label` bering.
5. **F12** bilan matn ranglari kontrastini tekshiring va 4.5:1 dan pastlarini to'q qiling.

## O'zingizni tekshiring

```quiz
? Faqat bezak uchun qo'yilgan rasmning `alt` i qanday bo'ladi?
- `alt` umuman yozilmaydi
+ `alt=""` — bo'sh
- `alt="rasm"`
- `alt="bezak rasm"`

? Faqat 🔍 belgisi bor tugmaga nom berish uchun?
- `title="🔍"`
+ `aria-label="Qidirish"`
- `alt="Qidirish"`
- `role="Qidirish"`

? Bosiladigan element uchun qaysi teg to'g'ri?
- `<div onclick>`
- `<span>`
+ `<button>`
- `<p>`

? Oddiy matn uchun eng kam kontrast nisbati qancha (WCAG AA)?
- 1.5 : 1
- 3 : 1
+ 4.5 : 1
- 10 : 1

? «Asosiy mazmunga o'tish» havolasi kim uchun foydali?
- Faqat qidiruv tizimlari uchun
+ Klaviatura va ekran o'qish dasturi bilan ishlaydiganlar uchun
- Faqat telefon foydalanuvchilari uchun
- Faqat sayt egasi uchun

? Ikkita `<nav>` bo'lsa, ularni qanday ajratish kerak?
- Ikkinchisini o'chirish
+ Har biriga har xil `aria-label` berish
- Ikkalasiga bir xil `id` berish
- `<div>` ga almashtirish
```

## Topshiriqlar

### 1. Belgili tugmalar · Oson

Uchta belgili tugma yozing: ▶ (ijro), ⏸ (pauza), 🔊 (ovoz). Har biriga `aria-label` bilan aniq nom bering.

```solution html
<button type="button" aria-label="Ijro etish">▶</button>
<button type="button" aria-label="Pauza">⏸</button>
<button type="button" aria-label="Ovozni yoqish">🔊</button>
```

### 2. To'g'ri alt · Oson

Ikkita rasm qo'ying: `mushuk.svg` — mazmunli rasm (aniq tavsif bilan) va `olma.svg` — paragraf yonidagi bezak (bo'sh `alt`).

```solution html
<img src="/static/img/frontend/mushuk.svg" alt="Sariq mushuk, quloqlari tik" width="120" height="120">
<p><img src="/static/img/frontend/olma.svg" alt="" width="24" height="24"> Mevalar haqida maqola.</p>
```

### 3. Kontrastni tuzating · O'rtacha

Quyidagi uchta blokda kontrast past. Ranglarni o'zgartirib, kontrastni kamida 4.5:1 ga yetkazing (fon rangi qolsin, faqat matn rangini o'zgartiring).

```html
<p style="background: white; color: #cbd5e1; padding: 6px;">Oq fonda och kulrang matn</p>
<p style="background: #fef08a; color: #fde047; padding: 6px;">Sariq fonda sariq matn</p>
<p style="background: #1e293b; color: #334155; padding: 6px;">To'q fonda to'q matn</p>
```

```solution html
<p style="background: white; color: #475569; padding: 6px;">Oq fonda to'q kulrang matn</p>
<p style="background: #fef08a; color: #713f12; padding: 6px;">Sariq fonda to'q jigarrang matn</p>
<p style="background: #1e293b; color: #f1f5f9; padding: 6px;">To'q fonda och matn</p>
```

### 4. Qulay forma · O'rtacha

Kirish formasini qulay qilib yozing:

* forma nomi `aria-labelledby` bilan `h2` dan olinadi;
* login va parol `label` bilan;
* parol ostida izoh, u maydonga `aria-describedby` bilan bog'langan;
* xato xabari `role="alert"` bilan, belgi va matn bilan (faqat rang emas);
* tugmalarga `:focus-visible` da 3px `outline`.

```solution html
<style>
  button:focus-visible, input:focus-visible { outline: 3px solid #2563eb; outline-offset: 2px; }
</style>
<h2 id="kirish-sarlavha">Tizimga kirish</h2>
<form aria-labelledby="kirish-sarlavha">
  <label for="k-login">Login:</label><br>
  <input type="text" id="k-login" name="login"><br>
  <label for="k-parol">Parol:</label><br>
  <input type="password" id="k-parol" name="parol" aria-describedby="k-izoh"><br>
  <small id="k-izoh">Kamida 8 belgi.</small>
  <div role="alert">⚠ Login yoki parol noto'g'ri.</div>
  <button type="submit">Kirish</button>
</form>
```

### 5. To'liq qulay sahifa · Qiyin

Sahifa yozing:

* sahifa boshida yashirin «Asosiy mazmunga o'tish» havolasi (Tab bosilganda ko'rinadi);
* `<header>` va unda `aria-label="Asosiy menyu"` li `<nav>`, joriy sahifa `aria-current="page"` bilan;
* `<main id="asosiy" tabindex="-1">`: `h1`, mazmunli `alt` li rasm, tartibli sarlavhalar (`h2`);
* `<footer>` da `aria-label="Pastki menyu"` li ikkinchi `<nav>`;
* hamma havolalar uchun ko'rinadigan `:focus-visible` uslubi;
* matnlar kontrasti yetarli (masalan, `#111827` oq fonda).

```solution html
<style>
  body { color: #111827; background: white; }
  .skip { position: absolute; left: -9999px; }
  .skip:focus { left: 10px; top: 10px; background: #111827; color: white; padding: 8px; }
  a:focus-visible { outline: 3px solid #f59e0b; outline-offset: 2px; }
</style>
<a class="skip" href="#asosiy">Asosiy mazmunga o'tish</a>
<header>
  <nav aria-label="Asosiy menyu">
    <a href="#" aria-current="page">Bosh sahifa</a> |
    <a href="#">Darslar</a> |
    <a href="#">Testlar</a>
  </nav>
</header>
<main id="asosiy" tabindex="-1">
  <h1>Bilimdon</h1>
  <img src="/static/img/frontend/manzara.svg" alt="Qorli tog'lar va quyosh" style="max-width: 100%;">
  <h2>Darslar</h2>
  <p>HTML, CSS va Python darslari.</p>
  <h2>Testlar</h2>
  <p>Har bir darsdan keyin kichik test.</p>
</main>
<footer>
  <nav aria-label="Pastki menyu">
    <a href="#">Aloqa</a> |
    <a href="#">Qoidalar</a>
  </nav>
</footer>
```
