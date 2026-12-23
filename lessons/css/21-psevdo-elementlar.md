---
title: Psevdo-elementlar va shaffoflik (opacity)
part: komponentlar
summary: Psevdo-element yozilishi (::); matn qismlari — ::first-line, ::first-letter, ::selection, ::marker; kontent qo'shish — ::before, ::after va content xususiyati; bezak belgilar; opacity, shaffof rasm va hover; matn xiralashmasligi uchun rgba
minutes: 25
w3s: css_pseudo_elements css_pseudo_elements_text css_pseudo_elements_content css_image_transparency
---

Psevdo-klass elementni holati bo'yicha tanlasa, **psevdo-element** elementning **bir qismini** tanlaydi yoki unga yangi qism qo'shadi: paragrafning birinchi harfi, birinchi qatori, ro'yxat markeri, element oldidan yoki keyinidan chiqadigan bezak. Psevdo-elementlar ikki nuqta bilan yoziladi: `p::first-line`.

## Qoidalar

1. Yozilishi: `selektor::psevdo-element`. Ikki nuqta psevdo-elementni psevdo-klassdan (bitta nuqta) ajratib turadi.
2. `::first-line` — blokning **birinchi qatori** (oyna kengligiga qarab o'zgaradi); `::first-letter` — birinchi harf.
3. `::selection` — foydalanuvchi sichqoncha bilan belgilagan matn; unga faqat `color`, `background` va bir nechta boshqa xususiyat beriladi.
4. `::marker` — ro'yxat bandining marker belgisi (nuqta yoki raqam).
5. `::before` va `::after` — element ichiga, kontentdan **oldin** va **keyin** qo'shimcha qism qo'shadi. `content` xususiyati **majburiy** (bo'sh bo'lsa ham: `content: "";`).
6. `content` ga beriladigan qiymatlar: matn (`"→ "`), bo'sh qator (`""`), atribut qiymati (`attr(href)`), hisoblagich (27-dars).
7. `opacity` — butun elementning shaffofligi: `1` — to'q, `0.5` — yarim, `0` — ko'rinmas. U ichidagi hamma narsaga (matnga ham) ta'sir qiladi.

## Matn qismlari

```html
<style>
  .maqola { max-width: 420px; font-family: Georgia, serif; line-height: 1.6; }
  .maqola p::first-letter { float: left; font-size: 3.2em; line-height: 1; margin: 4px 8px 0 0; color: #b91c1c; font-weight: bold; }
  .maqola p::first-line { font-variant: small-caps; color: #1e3a8a; }
  .maqola ::selection { background: #fde047; color: #0f172a; }
</style>
<div class="maqola">
  <p>Qadimda Samarqand Buyuk Ipak yo'lining eng muhim shaharlaridan biri bo'lgan. Bu yerda savdogarlar, olimlar va hunarmandlar uchrashgan. Matnning bir qismini sichqoncha bilan belgilab ko'ring.</p>
</div>
```

* `::first-letter` — birinchi harf katta, qizil va chapga suzgan (kitoblardagi bosh harf kabi);
* `::first-line` — birinchi qator ko'k va kichik bosh harflarda. Natija oynasi kengligini o'zgartirsangiz, qaysi so'zlar birinchi qatorga tushishi ham o'zgaradi;
* `::selection` — belgilangan matn sariq fonda.

### ::marker

```html
<style>
  .qadam li::marker { color: #16a34a; font-weight: bold; }
  .yulduz li::marker { content: "★ "; color: #f59e0b; }
</style>
<ol class="qadam"><li>Faylni oching</li><li>Kodni yozing</li><li>Saqlang</li></ol>
<ul class="yulduz"><li>Marker o'rnida yulduz</li><li>content bilan almashtirildi</li></ul>
```

## ::before va ::after

```html
<style>
  .eslatma::before { content: "💡 "; }
  .tashqi::after { content: " ↗"; color: #64748b; }
  .majburiy::after { content: " *"; color: #dc2626; }
  .narx::after { content: " so'm"; font-size: 0.8em; color: #64748b; }
  .chiziq { position: relative; padding-bottom: 8px; }
  .chiziq::after { content: ""; position: absolute; left: 0; bottom: 0; width: 50px; height: 4px; background: #2563eb; border-radius: 2px; }
</style>
<p class="eslatma">Har kuni 20 daqiqa mashq qiling.</p>
<p><a class="tashqi" href="https://developer.mozilla.org">MDN</a> — tashqi havola</p>
<p><label class="majburiy">Ism</label></p>
<p class="narx">25 000</p>
<h3 class="chiziq">Sarlavha ostidagi qisqa chiziq</h3>
```

* `::before` va `::after` HTML'ga hech narsa qo'shmaydi — qo'shimcha qism faqat CSS orqali ko'rinadi;
* ularning matni sichqoncha bilan belgilanmaydi va ekran o'quvchi dasturlar uni har doim ham o'qimaydi. Shuning uchun **muhim ma'lumotni** `content` ga yozmang — faqat bezak uchun;
* oxirgi misolda `content: ""` bo'sh, lekin `position: absolute`, o'lcham va fon berildi — bezak chiziq hosil bo'ldi.

### attr() bilan atribut qiymati

```html
<style>
  .chop a::after { content: " (" attr(href) ")"; font-size: 0.85em; color: #64748b; }
  .belgi { position: relative; display: inline-block; padding: 6px 12px; background: #e2e8f0; border-radius: 6px; }
  .belgi::after { content: attr(data-son); position: absolute; top: -8px; right: -8px; background: #dc2626; color: white;
                  font-size: 11px; min-width: 18px; height: 18px; line-height: 18px; text-align: center; border-radius: 9px; }
</style>
<p class="chop">Ko'proq: <a href="https://www.w3schools.com/css/">W3Schools</a></p>
<span class="belgi" data-son="5">Xabarlar</span>
```

* `attr(href)` — havola manzilini matn sifatida chiqardi (chop etiladigan sahifalarda foydali);
* `attr(data-son)` — HTML'dagi `data-son="5"` atributi qiymati qizil doirachada ko'rindi.

## Shaffoflik — opacity

```html
<style>
  .galereya img { width: 110px; margin: 4px; transition: opacity 0.3s; }
  .xira img { opacity: 0.4; }
  .xira img:hover { opacity: 1; }
  .fon { background: url("/static/img/frontend/manzara.svg") center / cover; padding: 14px; }
  .fon div { padding: 10px; margin: 6px 0; font-weight: bold; }
  .op { background: white; opacity: 0.6; }
  .rgba { background: rgba(255, 255, 255, 0.6); }
</style>
<div class="galereya xira">
  <img src="/static/img/frontend/olma.svg" alt="Olma">
  <img src="/static/img/frontend/mushuk.svg" alt="Mushuk">
  <img src="/static/img/frontend/manzara.svg" alt="Manzara">
</div>
<div class="fon">
  <div class="op">opacity: 0.6 — fon ham, matn ham xira</div>
  <div class="rgba">rgba(255, 255, 255, 0.6) — faqat fon shaffof</div>
</div>
```

* rasmlar xira turadi, sichqoncha ustiga kelganda to'liq ko'rinadi (`transition` o'tishni silliq qiladi — 39-dars);
* `opacity` matnni ham xiralashtirdi, `rgba` esa faqat fonni. Matn ustida shaffof fon kerak bo'lsa doim `rgba` ishlating.

## Nima qilish kerak

1. Psevdo-elementlarni ikki nuqta bilan yozing: `::before`, `::first-line`.
2. `::before`/`::after` ishlatsangiz, `content` ni birinchi qatorda yozing — usiz hech narsa chiqmaydi.
3. Bezak belgilar (ikonka, chiziq, strelka) uchun HTML'ga bo'sh `span` qo'shish o'rniga `::before` yoki `::after` ishlating.
4. Ro'yxat markerlarining rangini `::marker` bilan sayt rangiga moslang.
5. Rasmlarni xira qilib, `:hover` da `opacity: 1` qiling — galereyalarda qulay effekt.

## O'zingizni tekshiring

```quiz
? Psevdo-element qanday yoziladi?
- `p:first-line`
+ `p::first-line`
- `p.first-line`
- `p > first-line`

? `::before` ishlashi uchun qaysi xususiyat majburiy?
- `display`
- `position`
+ `content`
- `color`

? Paragrafning birinchi harfini tanlaydigan psevdo-element?
- `::first-line`
+ `::first-letter`
- `:first-child`
- `::marker`

? Sichqoncha bilan belgilangan matnning rangini o'zgartirish uchun?
- `:focus`
- `::highlight`
+ `::selection`
- `:checked`

? `a::after { content: attr(href); }` nima chiqaradi?
- Havola matnini ikki marta
+ Havoladan keyin uning manzilini
- Hech narsa
- `attr(href)` so'zini

? Matnni xiralashtirmasdan faqat fonni shaffof qilish uchun?
- `opacity: 0.5;`
+ `background: rgba(0, 0, 0, 0.5);`
- `visibility: 0.5;`
- `filter: opacity(0.5);`
```

## Topshiriqlar

### 1. Bosh harf · Oson

Paragrafning birinchi harfini 2.5em, qalin va binafsha qiling; birinchi qatori esa qalin bo'lsin.

```solution html
<style>
  p::first-letter { font-size: 2.5em; font-weight: bold; color: #7c3aed; }
  p::first-line { font-weight: bold; }
</style>
<p>Bir bor ekan, bir yo'q ekan, qadim zamonlarda bir dono chol yashagan ekan. U har kuni bog'ida mehnat qilar ekan.</p>
```

### 2. Strelkali havolalar · Oson

`.keyingi` class'li havolalardan keyin `::after` bilan « →» belgisini qo'shing, oldingi (`.oldingi`) havolalarning oldiga esa `::before` bilan «← » ni.

```solution html
<style>
  .keyingi::after { content: " →"; }
  .oldingi::before { content: "← "; }
</style>
<p><a class="oldingi" href="#">Oldingi dars</a> | <a class="keyingi" href="#">Keyingi dars</a></p>
```

### 3. Sarlavha bezagi · O'rtacha

`h2` ning ikki yonida chiziq bo'lsin: sarlavha markazda, chap va o'ngda 40px uzunlikdagi 2px li chiziqlar (`::before` va `::after`, `display: inline-block`, `vertical-align: middle`, matndan 10px uzoqda).

```solution html
<style>
  h2 { text-align: center; }
  h2::before, h2::after {
    content: "";
    display: inline-block;
    width: 40px;
    height: 2px;
    background: #0f766e;
    vertical-align: middle;
  }
  h2::before { margin-right: 10px; }
  h2::after { margin-left: 10px; }
</style>
<h2>Yangiliklar</h2>
```

### 4. Rangli markerli qadamlar · O'rtacha

5 qadamli raqamli ro'yxat yozing: markerlar to'q sariq va qalin (`::marker`), sichqoncha bilan belgilangan matn foni och yashil (`::selection`).

```solution html
<style>
  ol li::marker { color: #ea580c; font-weight: bold; }
  ol ::selection { background: #bbf7d0; }
</style>
<ol>
  <li>Kompyuterni yoqing</li>
  <li>Brauzerni oching</li>
  <li>Sayt manzilini yozing</li>
  <li>Darsni tanlang</li>
  <li>Mashqni bajaring</li>
</ol>
```

### 5. Mahsulot kartalari galereyasi · Qiyin

Uchta mahsulot kartasini yasang. Har kartada rasm (`opacity: 0.75`, hover'da 1), nom va narx. Narxdan keyin `::after` bilan « so'm», karta `data-chegirma` atributidagi qiymat esa o'ng yuqori burchakda `::before` bilan qizil belgi sifatida chiqsin (karta `position: relative`). Uchinchi kartada chegirma yo'q — unga `data-chegirma` bermang va belgi chiqmasin (`.karta[data-chegirma]::before` selektori ishlating).

```solution html
<style>
  .kartalar { display: flex; gap: 12px; font-family: Arial; }
  .karta { position: relative; width: 140px; padding: 10px; border: 1px solid #e2e8f0; border-radius: 10px; }
  .karta img { width: 100%; opacity: 0.75; }
  .karta:hover img { opacity: 1; }
  .karta h4 { margin: 6px 0 2px; }
  .narx::after { content: " so'm"; color: #64748b; font-size: 0.85em; }
  .karta[data-chegirma]::before {
    content: attr(data-chegirma);
    position: absolute;
    top: 6px;
    right: 6px;
    padding: 2px 6px;
    background: #dc2626;
    color: white;
    font-size: 12px;
    border-radius: 4px;
  }
</style>
<div class="kartalar">
  <div class="karta" data-chegirma="-20%">
    <img src="/static/img/frontend/olma.svg" alt="Olma">
    <h4>Olma</h4>
    <span class="narx">12 000</span>
  </div>
  <div class="karta" data-chegirma="-10%">
    <img src="/static/img/frontend/mushuk.svg" alt="O'yinchoq mushuk">
    <h4>O'yinchoq</h4>
    <span class="narx">45 000</span>
  </div>
  <div class="karta">
    <img src="/static/img/frontend/manzara.svg" alt="Manzara rasmi">
    <h4>Rasm</h4>
    <span class="narx">80 000</span>
  </div>
</div>
```
