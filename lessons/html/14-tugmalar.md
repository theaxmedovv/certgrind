---
title: Global atributlar va tugmalar
part: tuzilma
summary: Hamma elementda ishlaydigan atributlar — id, class, style, title, lang, dir, hidden, tabindex, contenteditable, spellcheck, draggable, data-*; button tegi, type va disabled; tugma va havola farqi; tugmaga uslub berish
minutes: 25
w3s: html_global_attributes html_buttons
---

Ba'zi atributlar istalgan HTML elementda ishlaydi — ular **global atributlar** deyiladi. Darsning ikkinchi qismida `<button>` — bosiladigan tugma o'rganiladi.

## Qoidalar

1. Global atributlar istalgan elementga yoziladi: `id`, `class`, `style`, `title`, `lang`, `dir`, `hidden`, `tabindex`, `contenteditable`, `spellcheck`, `draggable`, `data-*`.
2. Mantiqiy (boolean) atributlar qiymatsiz yoziladi: `hidden`, `disabled`. Ularning bo'lishi — «ha», yo'qligi — «yo'q».
3. O'z ma'lumotingizni elementda saqlash uchun `data-` bilan boshlanadigan atribut ishlatiladi: `data-narx="5000"`.
4. Tugma `<button>` bilan yoziladi va doim `type` atributi beriladi: `button`, `submit` yoki `reset`.
5. Tugma **amal** bajaradi (yuborish, ochish, hisoblash), havola esa **boshqa sahifaga** olib boradi. Ularni almashtirib ishlatmang.
6. Tugma matni nima bo'lishini aniq aytsin: «Yuborish», «Saqlash», «Bekor qilish».

## Global atributlar

| Atribut | Nima qiladi |
|---|---|
| `id`, `class`, `style` | Nom va uslub (oldingi darslar) |
| `title` | Sichqoncha ustida chiqadigan izoh |
| `lang` | Element matni tili: `lang="en"` |
| `dir` | Matn yo'nalishi: `ltr` (chapdan o'ngga) yoki `rtl` |
| `hidden` | Elementni yashiradi |
| `tabindex` | **Tab** tugmasi bilan o'tish tartibi |
| `contenteditable` | Element matnini foydalanuvchi o'zgartira oladi |
| `spellcheck` | Imlo tekshiruvini yoqadi yoki o'chiradi |
| `draggable` | Elementni sichqoncha bilan sudrash mumkinmi |
| `translate` | Tarjima dasturlari matnni tarjima qilsinmi (`yes`/`no`) |
| `accesskey` | Elementga tez o'tish tugmasi |
| `data-*` | O'z ma'lumotingizni saqlash |

```html
<p title="Bu izoh">Sichqonchani shu paragraf ustiga olib boring.</p>
<p hidden>Bu paragraf yashirilgan — ko'rinmaydi.</p>
<p contenteditable="true" style="border: 1px dashed gray; padding: 6px;">Bu matnni bosing va o'zgartiring.</p>
<p dir="rtl">Bu paragraf o'ng tomondan boshlanadi.</p>
<p lang="en" translate="no">Hello, world!</p>
```

* `hidden` — paragraf sahifada yo'q, lekin kodda bor;
* `contenteditable="true"` — matnni tahrirlash mumkin (sahifa yangilansa, o'zgarish yo'qoladi);
* `dir="rtl"` — arab va ibroniy tillari uchun yo'nalish;
* `translate="no"` — tarjima dasturi bu matnga tegmaydi.

### tabindex

**Tab** tugmasi havolalar, tugmalar va forma maydonlari orasida o'tadi. `tabindex="0"` oddiy elementni ham shu ro'yxatga qo'shadi; `tabindex="-1"` elementni ro'yxatdan chiqaradi:

```html
<style>
  [tabindex]:focus { outline: 3px solid orange; }
</style>
<p>Natija oynasini bosing va <b>Tab</b> tugmasini bir necha marta bosing:</p>
<div tabindex="0" style="padding: 6px;">Birinchi div (tabindex="0")</div>
<a href="#">Havola — odatda Tab bilan tanlanadi</a>
<div tabindex="0" style="padding: 6px;">Ikkinchi div (tabindex="0")</div>
```

Musbat qiymatlar (`tabindex="1"`, `"2"`) tartibni chalkashtiradi, ularni ishlatmang.

### data-* atributlari

`data-` dan keyin o'zingiz istagan nom yoziladi. Bu ma'lumot sahifada ko'rinmaydi, lekin CSS va JavaScript uni o'qiy oladi:

```html
<style>
  li[data-turi="meva"] { color: green; }
  li[data-turi="sabzavot"] { color: brown; }
</style>
<ul>
  <li data-turi="meva" data-narx="15000">Olma</li>
  <li data-turi="sabzavot" data-narx="5000">Kartoshka</li>
  <li data-turi="meva" data-narx="20000">Nok</li>
</ul>
```

`li[data-turi="meva"]` — atribut selektori: `data-turi` qiymati `meva` bo'lgan bandlar (CSS kursida batafsil).

## button tegi

```html
<button type="button">Oddiy tugma</button>
<button type="button" disabled>O'chirilgan tugma</button>
<button type="button" title="Sozlamalarni ochish">⚙ Sozlamalar</button>
```

`type` qiymatlari:

| type | Nima qiladi |
|---|---|
| `button` | Hech narsa qilmaydi — amalni JavaScript beradi |
| `submit` | Formani yuboradi (forma ichida odatiy qiymat) |
| `reset` | Forma maydonlarini boshlang'ich holatga qaytaradi |

```html
<form>
  <input type="text" name="ism" value="Aziza">
  <button type="submit">Yuborish</button>
  <button type="reset">Tozalash</button>
</form>
<p>Ismni o'zgartiring va «Tozalash» ni bosing — qiymat qaytadi.</p>
```

`disabled` — tugmani o'chiradi: u xira ko'rinadi va bosilmaydi.

### Tugma va havola

| | `<button>` | `<a href>` |
|---|---|---|
| Vazifasi | Amal bajarish | Boshqa sahifaga o'tish |
| Misol | «Yuborish», «Saqlash», «Yopish» | «Biz haqimizda», «Keyingi dars» |

Havola tugmaga o'xshab bezatilishi mumkin (8-dars), lekin u baribir havola bo'lib qoladi.

JavaScript bilan tugmaga amal biriktiriladi. Bu natija oynasida ishlamaydi, kodni faqat ko'ring:

```htm
<button type="button" onclick="alert('Salom!')">Salom de</button>
```

## Tugmaga uslub berish

```html
<style>
  .btn {
    background-color: #2563eb;
    color: white;
    border: none;
    padding: 10px 20px;
    font-size: 16px;
    border-radius: 6px;
    cursor: pointer;
  }
  .btn:hover { background-color: #1d4ed8; }
  .btn:disabled { background-color: #94a3b8; cursor: not-allowed; }
  .btn-ikkinchi { background-color: white; color: #2563eb; border: 2px solid #2563eb; }
</style>
<button type="button" class="btn">Asosiy</button>
<button type="button" class="btn btn-ikkinchi">Ikkinchi darajali</button>
<button type="button" class="btn" disabled>O'chirilgan</button>
```

* `border: none` — odatiy chegarani olib tashlaydi;
* `cursor: pointer` — sichqoncha ko'rsatkichi qo'l shakliga o'tadi;
* `:hover` — sichqoncha ustidagi holat, `:disabled` — o'chirilgan holat.

## Nima qilish kerak

1. Saytingizdagi bir paragrafga `title` izoh bering.
2. Bitta elementga `contenteditable="true"` qo'shib, matnini o'zgartirib ko'ring.
3. Ro'yxat bandlariga `data-` atributi bilan qo'shimcha ma'lumot yozing va CSS'da undan foydalaning.
4. Ikki xil tugma yasang: asosiy va ikkinchi darajali, `:hover` holati bilan.
5. Sahifada **Tab** tugmasini bosib, qaysi elementlar tanlanishini kuzating.

## O'zingizni tekshiring

```quiz
? Global atribut nima?
- Faqat `<body>` da ishlaydigan atribut
+ Istalgan HTML elementda ishlaydigan atribut
- Faqat formada ishlaydigan atribut
- Butun saytga ta'sir qiladigan atribut

? Elementni yashiradigan atribut qaysi?
- `display`
+ `hidden`
- `invisible`
- `none`

? O'z ma'lumotingizni saqlash uchun atribut qanday nomlanadi?
- `info-narx`
+ `data-narx`
- `my-narx`
- `value-narx`

? Formani yuboradigan tugma turi qaysi?
- `type="button"`
+ `type="submit"`
- `type="reset"`
- `type="send"`

? Tugmani o'chirib qo'yish (bosilmaydigan qilish) uchun?
+ `disabled`
- `hidden`
- `readonly`
- `off`

? «Biz haqimizda» sahifasiga o'tish uchun nima ishlatiladi?
- `<button type="button">`
+ `<a href="about.html">`
- `<button type="submit">`
- `<div onclick>`
```

## Topshiriqlar

### 1. Tahrirlanadigan eslatma · Oson

«Eslatma» sarlavhasi va uning ostida tahrirlanadigan (`contenteditable`) paragraf yozing. Paragrafga 1px nuqtali chegara va padding 8px bering, `title` izohi «Bosing va yozing» bo'lsin.

```solution html
<h3>Eslatma</h3>
<p contenteditable="true" title="Bosing va yozing" style="border: 1px dotted gray; padding: 8px;">Bu yerga eslatma yozing...</p>
```

### 2. Uchta tugma · Oson

Uchta tugma yozing: «Saqlash» (`button`), «Yuborish» (`submit`) va «O'chirilgan» (`disabled`). Hammasi `type` atributi bilan.

```solution html
<button type="button">Saqlash</button>
<button type="submit">Yuborish</button>
<button type="button" disabled>O'chirilgan</button>
```

### 3. Kategoriyalar · O'rtacha

Kitoblar ro'yxatini yozing (kamida 4 ta). Har bir bandga `data-janr` atributi bering: `roman` yoki `sher`. CSS bilan romanlar ko'k, she'rlar binafsha bo'lsin.

```solution html
<style>
  li[data-janr="roman"] { color: blue; }
  li[data-janr="sher"] { color: purple; }
</style>
<ul>
  <li data-janr="roman">O'tkan kunlar</li>
  <li data-janr="sher">Navoiy g'azallari</li>
  <li data-janr="roman">Kecha va kunduz</li>
  <li data-janr="sher">Cho'lpon she'rlari</li>
</ul>
```

### 4. Tugmalar to'plami · O'rtacha

Uch xil tugma uslubini yozing: `.btn-yashil` (fon `#16a34a`), `.btn-qizil` (fon `#dc2626`) va `.btn-kontur` (oq fon, 2px kulrang chegara). Umumiy `.btn` class'ida: chegarasiz, padding `8px 16px`, burchak 4px, `cursor: pointer`. Hammasiga `:hover` da `opacity: 0.8`.

```solution html
<style>
  .btn { border: none; padding: 8px 16px; border-radius: 4px; cursor: pointer; color: white; }
  .btn:hover { opacity: 0.8; }
  .btn-yashil { background-color: #16a34a; }
  .btn-qizil { background-color: #dc2626; }
  .btn-kontur { background-color: white; color: #374151; border: 2px solid gray; }
</style>
<button type="button" class="btn btn-yashil">Tasdiqlash</button>
<button type="button" class="btn btn-qizil">O'chirish</button>
<button type="button" class="btn btn-kontur">Bekor qilish</button>
```

### 5. Sozlamalar paneli · Qiyin

Panel yasang:

* `h3` sarlavha va `tabindex="0"` li uchta sozlama bandi (`div`), har birida `data-sozlama` atributi (`til`, `mavzu`, `ovoz`);
* bandlarga `:focus` holatida 3px ko'k `outline`;
* `hidden` atributli paragraf «Yashirin sozlamalar»;
* pastda ikkita tugma: «Saqlash» (asosiy, ko'k) va «Bekor qilish» (`reset` emas, `button`, kontur uslubda);
* «Saqlash» tugmasiga `title` izoh.

```solution html
<style>
  .band { padding: 8px; border-bottom: 1px solid #e5e7eb; }
  .band:focus { outline: 3px solid #2563eb; }
  .btn { padding: 8px 16px; border-radius: 4px; cursor: pointer; }
  .asosiy { background-color: #2563eb; color: white; border: none; }
  .kontur { background-color: white; color: #2563eb; border: 2px solid #2563eb; }
</style>
<h3>Sozlamalar</h3>
<div class="band" tabindex="0" data-sozlama="til">Til: O'zbekcha</div>
<div class="band" tabindex="0" data-sozlama="mavzu">Mavzu: Yorug'</div>
<div class="band" tabindex="0" data-sozlama="ovoz">Ovoz: Yoqilgan</div>
<p hidden>Yashirin sozlamalar</p>
<p>
  <button type="button" class="btn asosiy" title="O'zgarishlarni saqlash">Saqlash</button>
  <button type="button" class="btn kontur">Bekor qilish</button>
</p>
```
