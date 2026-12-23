---
title: Float, clear va inline-block
part: joylashuv
summary: float: left, right, none — rasmni matn bilan o'rab olish; clear — float'dan keyin yangi qatordan boshlash; clearfix (overflow: auto va display: flow-root); float bilan ustunlar va rasm galereyasi; inline-block bilan yonma-yon bloklar; inline, inline-block va block farqi
minutes: 25
w3s: css_float css_float_clear css_float_examples css_inline-block
---

`float` dastlab gazeta va jurnallardagi kabi rasmni matn bilan o'rab olish uchun yaratilgan: rasm chapga yoki o'ngga «suzib» chiqadi, matn esa uning yonidan oqib o'tadi. Ilgari float bilan butun sahifa maketlari qurilgan, hozir buning uchun flexbox va grid bor. Lekin rasmni matn bilan o'rash uchun float hali ham eng to'g'ri usul.

## Qoidalar

1. `float: left` — element chapga suzadi, qolgan kontent uning o'ng tomonidan oqadi; `float: right` — aksincha; `none` — standart.
2. Float bo'lgan element oddiy oqimdan qisman chiqadi: undan keyingi **matn** uni aylanib o'tadi, lekin keyingi **blok** uning ostiga kirib ketishi mumkin.
3. `clear: left`, `clear: right` yoki `clear: both` — element float'lar yonida emas, ularning **ostida** boshlanadi.
4. Ota-element ichidagi hamma bolalar float bo'lsa, ota-element balandligi nolga tushadi. Buni **clearfix** tuzatadi: ota-elementga `display: flow-root` (zamonaviy) yoki `overflow: auto`.
5. Float'li ustunlarda `box-sizing: border-box` bering — aks holda padding tufayli ustunlar sig'may, pastga tushib ketadi.
6. `display: inline-block` — elementlar yonma-yon turadi, `width`/`height`/`padding`/`margin` to'liq ishlaydi va float'dagidek tozalash kerak emas.
7. Inline-block elementlar orasida HTML'dagi probel tufayli kichik bo'sh joy chiqadi; ularni yuqori chiziq bo'yicha tekislash uchun `vertical-align: top` yoziladi.

## Rasmni matn bilan o'rash

```html
<style>
  .chap { float: left; width: 110px; margin: 0 12px 6px 0; }
  .ong { float: right; width: 110px; margin: 0 0 6px 12px; }
  p { font-family: Arial; line-height: 1.5; }
</style>
<p><img class="chap" src="/static/img/frontend/olma.svg" alt="Olma">
Olma — eng ko'p tarqalgan mevalardan biri. Rasm chapga suzib chiqdi, shuning uchun bu matn uning o'ng tomonidan oqib o'tmoqda. Rasm tugagach, matn yana butun kenglikda davom etadi. Olmada vitaminlar ko'p, uni xom holda ham, murabbo qilib ham iste'mol qilish mumkin.</p>
<p><img class="ong" src="/static/img/frontend/mushuk.svg" alt="Mushuk">
Bu paragrafda rasm o'ngga suzgan. Matn endi rasmning chap tomonidan oqadi. Margin rasm bilan matn orasida bo'sh joy qoldiradi — u bo'lmasa, harflar rasmga yopishib qoladi.</p>
```

* `float: left` — rasm chapda, matn o'ngdan aylanib o'tdi;
* margin faqat matn tomonga berildi: chap rasmga o'ngdan, o'ng rasmga chapdan.

## clear va clearfix

```html
<style>
  .k { float: left; width: 80px; height: 60px; margin: 4px; background: #93c5fd; }
  .oddiy { background: #fde68a; padding: 6px; }
  .tozala { clear: both; background: #bbf7d0; padding: 6px; }
</style>
<div class="k"></div><div class="k"></div>
<div class="oddiy">clear yo'q — bu blok float'lar ostiga kirib ketdi, matni esa yonida</div>
<div style="height: 80px;"></div>
<div class="k"></div><div class="k"></div>
<div class="tozala">clear: both — float'lar ostidan, yangi qatordan boshlandi</div>
```

* sariq blok ko'k kvadratlarning ostiga kirdi (foni ularning orqasida), faqat matni ularni aylanib o'tdi;
* yashil blokka `clear: both` berildi — u ikkala tomondagi float'lardan keyin boshlandi.

### Balandligi yo'qolgan ota-element

```html
<style>
  .ota { border: 3px solid #dc2626; padding: 4px; margin-bottom: 70px; }
  .ota img { float: left; width: 80px; }
  .tuzatilgan { border-color: #16a34a; display: flow-root; }
</style>
<div class="ota"><img src="/static/img/frontend/olma.svg" alt="Olma"> Qizil ramka rasmni o'ramadi</div>
<div class="ota tuzatilgan"><img src="/static/img/frontend/olma.svg" alt="Olma"> display: flow-root — yashil ramka rasmni to'liq o'radi</div>
```

* qizil ramkada rasm float bo'lgani uchun ota-element uni «ko'rmadi» va balandligi faqat matncha bo'ldi — rasm ramkadan pastga chiqib ketdi;
* `display: flow-root` ota-elementni float'li bolalarini ham hisobga olishga majbur qiladi. Eski usul — `overflow: auto`.

## Float bilan ustunlar

```html
<style>
  * { box-sizing: border-box; }
  .qator { display: flow-root; }
  .ustun { float: left; width: 33.33%; padding: 10px; }
  .ustun div { background: #e0e7ff; padding: 14px; text-align: center; }
  .galereya img { float: left; width: 25%; padding: 4px; }
</style>
<div class="qator">
  <div class="ustun"><div>1-ustun</div></div>
  <div class="ustun"><div>2-ustun</div></div>
  <div class="ustun"><div>3-ustun</div></div>
</div>
<div class="qator galereya">
  <img src="/static/img/frontend/olma.svg" alt="Olma">
  <img src="/static/img/frontend/mushuk.svg" alt="Mushuk">
  <img src="/static/img/frontend/manzara.svg" alt="Manzara">
  <img src="/static/img/frontend/avatar.svg" alt="Avatar">
</div>
```

* uchta ustun har biri 33.33% — birga 100%; `border-box` padding'ni shu foiz ichida qoldiradi;
* galereyada 4 ta rasm, har biri 25%.

Bu usul eski saytlarda ko'p uchraydi. Yangi maketlar uchun flexbox (49-dars) va grid (51-dars) ancha qulay.

## inline-block

```html
<style>
  .i, .ib, .b { background: #fecaca; border: 1px solid #b91c1c; width: 90px; height: 50px; padding: 4px; margin: 4px; }
  .i { display: inline; }
  .ib { display: inline-block; background: #bbf7d0; border-color: #15803d; vertical-align: top; }
  .b { display: block; background: #bfdbfe; border-color: #1d4ed8; }
</style>
<p>inline: <span class="i">bir</span><span class="i">ikki</span> — width va height ishlamadi.</p>
<p>inline-block: <span class="ib">bir</span><span class="ib">ikki</span> — yonma-yon va o'lchamli.</p>
<p>block: <span class="b">bir</span><span class="b">ikki</span> — o'lchamli, lekin har biri yangi qatorda.</p>
```

| | inline | inline-block | block |
|---|---|---|---|
| Yonma-yon turadimi | ha | ha | yo'q |
| width / height | ishlamaydi | ishlaydi | ishlaydi |
| vertikal margin / padding joy oladimi | yo'q | ha | ha |

## Nima qilish kerak

1. Maqoladagi rasmlarni `float` va margin bilan matn ichiga joylashtiring.
2. Float'li bolalari bor ota-elementga darhol `display: flow-root` yozing.
3. Float'dan keyin yangi qatordan boshlanishi kerak bo'lgan blokka `clear: both` bering.
4. Kichik yonma-yon elementlar (teglar, tugmalar, belgilar) uchun `inline-block` ishlating.
5. Butun sahifa maketini float bilan qurmang — buning uchun flexbox va grid'ni o'rganasiz.

## O'zingizni tekshiring

```quiz
? Rasm o'ngda turib, matn uning chap tomonidan oqishi uchun?
- `float: left;`
+ `float: right;`
- `clear: right;`
- `text-align: right;`

? Element float'lar yonida emas, ostida boshlanishi uchun?
- `float: none;`
+ `clear: both;`
- `display: block;`
- `overflow: hidden;`

? Ota-element float'li bolalarini o'rab olishi uchun zamonaviy usul?
- `float: both;`
- `clear: inside;`
+ `display: flow-root;`
- `height: auto;`

? Yonma-yon turadigan va `height` ishlaydigan element?
- `display: inline;`
+ `display: inline-block;`
- `display: block;`
- `float: none;`

? Uch ustunli float maketda `width: 33.33%; padding: 10px;` ustunlar pastga tushib ketdi. Sababi?
- float noto'g'ri yozilgan
+ padding kenglikka qo'shildi — `box-sizing: border-box` kerak
- clear berilmagan
- ustunlar soni ko'p
```

## Topshiriqlar

### 1. Maqoladagi rasm · Oson

Paragraf boshiga `mushuk.svg` rasmini qo'ying: kengligi 120px, chapga suzsin, o'ng va pastdan 10px margin. Paragrafda kamida uch gap bo'lsin.

```solution html
<style>
  img { float: left; width: 120px; margin: 0 10px 10px 0; }
</style>
<p><img src="/static/img/frontend/mushuk.svg" alt="Mushuk">
Mushuklar uy hayvonlari orasida eng mashhurlaridan biri. Ular kunning ko'p qismini uxlab o'tkazadi. Mushuklar juda toza bo'ladi va o'zini tez-tez yalab tozalaydi.</p>
```

### 2. Pastdagi izoh · Oson

Chapga suzgan 100px li rasm va qisqa matndan keyin «Manba: maktab arxivi» izohini yozing. Izoh rasmdan pastda boshlansin (`clear`).

```solution html
<style>
  img { float: left; width: 100px; margin-right: 10px; }
  .izoh { clear: both; color: #64748b; font-size: 13px; }
</style>
<img src="/static/img/frontend/olma.svg" alt="Olma">
<p>Olma bog'i.</p>
<p class="izoh">Manba: maktab arxivi</p>
```

### 3. Teglar qatori · O'rtacha

Maqola teglarini `inline-block` bilan yozing: «HTML», «CSS», «Dizayn», «Veb». Har teg: padding 4px 10px, fon `#ede9fe`, binafsha matn, 999px yumaloq burchak, o'ngdan 6px margin.

```solution html
<style>
  .teg { display: inline-block; padding: 4px 10px; margin: 0 6px 6px 0; background: #ede9fe; color: #6d28d9; border-radius: 999px; font-size: 14px; }
</style>
<span class="teg">HTML</span>
<span class="teg">CSS</span>
<span class="teg">Dizayn</span>
<span class="teg">Veb</span>
```

### 4. Ikki ustun · O'rtacha

Float bilan ikki ustunli maket yasang: chap ustun 30% (menyu), o'ng ustun 70% (matn). Ikkalasida 12px padding, har xil fon. Ota-element float'larni o'rab olsin, ostida esa butun kenglikdagi «pastki qism» bloki bo'lsin.

```solution html
<style>
  * { box-sizing: border-box; }
  .maket { display: flow-root; }
  .menyu { float: left; width: 30%; padding: 12px; background: #e2e8f0; }
  .asosiy { float: left; width: 70%; padding: 12px; background: #f8fafc; }
  .past { padding: 12px; background: #1e293b; color: white; }
</style>
<div class="maket">
  <div class="menyu">Menyu</div>
  <div class="asosiy">Asosiy matn shu yerda.</div>
</div>
<div class="past">Pastki qism</div>
```

### 5. Rasmli yangiliklar · Qiyin

Uchta yangilik bloki yozing. Har birida 90px li rasm (birinchi va uchinchisida chapda, ikkinchisida o'ngda), sarlavha va matn. Har blok rasmni to'liq o'rab olsin (`flow-root`), bloklar orasida 1px chiziq va 12px padding. Rasmga matn tomondan 12px margin bering.

```solution html
<style>
  .yangilik { display: flow-root; padding: 12px 0; border-bottom: 1px solid #e2e8f0; font-family: Arial; }
  .yangilik img { width: 90px; }
  .yangilik h3 { margin: 0 0 4px; font-size: 17px; }
  .yangilik p { margin: 0; color: #475569; }
  .chap img { float: left; margin-right: 12px; }
  .ong img { float: right; margin-left: 12px; }
</style>
<div class="yangilik chap">
  <img src="/static/img/frontend/olma.svg" alt="Olma">
  <h3>Bog'da hosil yig'ildi</h3>
  <p>Maktab bog'idan 200 kg olma terildi.</p>
</div>
<div class="yangilik ong">
  <img src="/static/img/frontend/mushuk.svg" alt="Mushuk">
  <h3>Tirik burchak</h3>
  <p>Biologiya xonasida yangi tirik burchak ochildi.</p>
</div>
<div class="yangilik chap">
  <img src="/static/img/frontend/manzara.svg" alt="Tog'lar">
  <h3>Sayohat</h3>
  <p>7-sinflar tog'larga sayohatga chiqdi.</p>
</div>
```
