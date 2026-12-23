---
title: CSS position — static, relative, absolute, fixed, sticky va z-index
part: joylashuv
summary: position qiymatlari; top, right, bottom, left bilan siljitish; relative — o'z joyiga nisbatan; absolute — eng yaqin joylashgan ota-elementga nisbatan; fixed — oynaga nisbatan; sticky — surilganda yopishib qolish; ustma-ust tushish va z-index
minutes: 30
w3s: css_position css_positioning_fixed_absolute css_positioning_sticky css_position_offset css_z-index
---

Odatda elementlar sahifada ketma-ket, HTML'da yozilgan tartibda joylashadi. `position` bu tartibdan chiqib, elementni aniq joyga qo'yish imkonini beradi: biror burchakka, ekranning chetiga yoki boshqa element ustiga. Saytlardagi yopishib turadigan menyu, rasm ustidagi belgi, «tepaga» tugmasi — hammasi shu xususiyat bilan qilinadi.

## Qoidalar

1. `position: static` — standart holat: element oddiy oqimda turadi, `top`/`left` ishlamaydi.
2. `top`, `right`, `bottom`, `left` — siljitish qiymatlari. Ular faqat `static` dan boshqa position'da ishlaydi.
3. `relative` — element o'z oddiy joyiga nisbatan siljiydi, lekin eski joyi bo'sh qoladi (qo'shnilar surilmaydi).
4. `absolute` — element oqimdan chiqadi (joy egallamaydi) va **eng yaqin joylashgan** (position'i `static` bo'lmagan) ota-elementga nisbatan qo'yiladi. Bunday ota-element bo'lmasa — sahifaga nisbatan.
5. `fixed` — element brauzer oynasiga nisbatan turadi: sahifa surilsa ham joyidan qimirlamaydi.
6. `sticky` — oddiy oqimda turadi, surilib berilgan chegaraga (`top: 0`) yetganda yopishib qoladi. `top` (yoki boshqa chet) albatta beriladi.
7. Elementlar ustma-ust tushsa, `z-index` kattasi ustda turadi. `z-index` faqat joylashgan (position berilgan) elementlarga ishlaydi.

## static va relative

```html
<style>
  .b { width: 160px; padding: 10px; margin: 6px 0; background: #bfdbfe; border: 2px solid #1d4ed8; }
  .rel { position: relative; left: 40px; top: 10px; background: #fde68a; border-color: #b45309; }
</style>
<div class="b">1 — static</div>
<div class="b rel">2 — relative; left: 40px; top: 10px</div>
<div class="b">3 — static</div>
```

* 2-blok o'z joyidan 40px o'ngga va 10px pastga siljidi;
* uning eski joyi saqlangan: 3-blok surilmadi, shuning uchun 2-blok uning ustiga biroz chiqdi;
* `left: 40px` «chapdan 40px uzoqlash», ya'ni o'ngga siljish degani.

## absolute

```html
<style>
  .ota { position: relative; height: 160px; background: #f1f5f9; border: 2px dashed #64748b; }
  .burchak { position: absolute; padding: 6px 10px; background: #f43f5e; color: white; }
  .yt { top: 0; right: 0; }
  .pc { bottom: 10px; left: 10px; }
  .markaz { top: 50%; left: 50%; transform: translate(-50%, -50%); background: #16a34a; }
</style>
<div class="ota">
  position: relative — ota-element
  <div class="burchak yt">top: 0; right: 0</div>
  <div class="burchak pc">bottom: 10px; left: 10px</div>
  <div class="burchak markaz">markazda</div>
</div>
```

* ota-elementga `position: relative` berildi — u absolute bolalar uchun **sanoq nuqtasi** bo'ldi;
* `top: 0; right: 0` — o'ng yuqori burchak, `bottom: 10px; left: 10px` — chap pastdan 10px;
* markazlash: chap-yuqori burchagi o'rtaga qo'yildi, keyin `transform: translate(-50%, -50%)` blokni o'z o'lchamining yarmicha orqaga surdi (transform 37-darsda);
* absolute elementlar joy egallamaydi — ota-elementning balandligi ularga qarab o'smaydi, shuning uchun `height` berildi.

Ota-elementga `position: relative` yozish esdan chiqsa, absolute bola butun sahifaning burchagiga uchib ketadi.

### Rasm ustidagi belgi

```html
<style>
  .karta { position: relative; width: 220px; }
  .karta img { width: 100%; display: block; border-radius: 8px; }
  .belgi { position: absolute; top: 8px; left: 8px; background: #dc2626; color: white; font: bold 12px Arial; padding: 3px 8px; border-radius: 4px; }
</style>
<div class="karta">
  <img src="/static/img/frontend/manzara.svg" alt="Tog' manzarasi">
  <span class="belgi">-30%</span>
</div>
```

## fixed va sticky

`fixed` element brauzer oynasiga yopishadi. Bu yerda natija oynasi kichik bo'lgani uchun g'oyani kodda ko'ring:

```css
.tepaga {
  position: fixed;
  right: 20px;
  bottom: 20px;   /* oynaning o'ng pastki burchagida turadi, sahifa surilsa ham */
}
```

`sticky` ni ichki aylantiriladigan blokda sinab ko'ring — ichini pastga suring:

```html
<style>
  .oyna { height: 180px; overflow-y: auto; border: 2px solid #334155; font-family: Arial; }
  .sarlavha { position: sticky; top: 0; background: #0f766e; color: white; padding: 8px; margin: 0; }
  .oyna p { margin: 0; padding: 8px; border-bottom: 1px solid #e2e8f0; }
</style>
<div class="oyna">
  <h3 class="sarlavha">A harfi</h3>
  <p>Anor</p><p>Archa</p><p>Ari</p><p>Avtobus</p>
  <h3 class="sarlavha">B harfi</h3>
  <p>Bodring</p><p>Bulut</p><p>Bo'ri</p><p>Bayroq</p>
  <h3 class="sarlavha">D harfi</h3>
  <p>Daraxt</p><p>Daryo</p><p>Do'st</p>
</div>
```

* sarlavha avval oddiy turadi; surilib tepaga (`top: 0`) yetganda yopishib qoladi;
* keyingi sarlavha kelganda u oldingisini surib chiqaradi — telefon kontaktlar ro'yxatidagi kabi;
* `top` berilmasa `sticky` ishlamaydi.

## z-index — kim ustda

```html
<style>
  .sahna { position: relative; height: 150px; }
  .q { position: absolute; width: 110px; height: 80px; padding: 6px; color: white; font: bold 14px Arial; }
  .q1 { top: 0; left: 0; background: #2563eb; z-index: 1; }
  .q2 { top: 30px; left: 60px; background: #dc2626; z-index: 3; }
  .q3 { top: 60px; left: 120px; background: #16a34a; z-index: 2; }
</style>
<div class="sahna">
  <div class="q q1">z-index: 1</div>
  <div class="q q2">z-index: 3</div>
  <div class="q q3">z-index: 2</div>
</div>
```

* qizil (3) eng ustda, yashil (2) undan pastda, ko'k (1) eng ostida;
* `z-index` berilmasa, HTML'da keyin yozilgan element ustda turadi;
* manfiy qiymat (`z-index: -1`) elementni boshqalar ostiga tushiradi.

## Nima qilish kerak

1. Absolute element ishlatsangiz, uning ota-elementiga darhol `position: relative` yozing.
2. Saytning yuqori menyusini `position: sticky; top: 0;` bilan yopishtiring.
3. «Tepaga qaytish» yoki chat tugmasini `position: fixed` bilan o'ng pastki burchakka qo'ying.
4. `z-index` qiymatlarini tartibli tanlang (1, 10, 100) — tasodifiy 9999 lar keyin chalkashlik keltiradi.
5. Element kutilmagan joyda chiqsa, **F12** da uning va ota-elementlarining `position` qiymatini tekshiring.

## O'zingizni tekshiring

```quiz
? `position: static` elementga `top: 20px` berilsa nima bo'ladi?
- 20px pastga siljiydi
+ Hech narsa — siljitish ishlamaydi
- 20px tepaga siljiydi
- Element yo'qoladi

? `position: absolute` element nimaga nisbatan joylashadi?
- Har doim brauzer oynasiga
- O'zining oddiy joyiga
+ position'i static bo'lmagan eng yaqin ota-elementga
- Birinchi ota-elementga, position'idan qat'i nazar

? Sahifa surilganda ham ekranda bir joyda turadigan element uchun?
- `position: relative;`
- `position: absolute;`
+ `position: fixed;`
- `position: static;`

? `position: relative; left: 30px;` elementni qayerga siljitadi?
- 30px chapga
+ 30px o'ngga
- 30px pastga
- 30px tepaga

? `sticky` ishlashi uchun nima albatta kerak?
- `z-index`
+ `top` kabi chet qiymati
- `width`
- `display: block`

? Ikki element ustma-ust: biriga `z-index: 5`, ikkinchisiga `z-index: 2`. Qaysi biri ustda?
+ `z-index: 5` bo'lgani
- `z-index: 2` bo'lgani
- HTML'da birinchi yozilgani
- Kattaroq o'lchamlisi
```

## Topshiriqlar

### 1. Siljigan blok · Oson

Uchta blok yozing. O'rtadagisini `position: relative` bilan 30px o'ngga va 15px tepaga siljiting.

```solution html
<style>
  .b { width: 150px; padding: 10px; margin: 6px 0; background: #e0e7ff; }
  .siljigan { position: relative; left: 30px; top: -15px; background: #fbcfe8; }
</style>
<div class="b">Birinchi</div>
<div class="b siljigan">Ikkinchi</div>
<div class="b">Uchinchi</div>
```

### 2. Yangi belgisi · Oson

Kartaning o'ng yuqori burchagida «Yangi» yozuvli belgi bo'lsin: karta `position: relative`, belgi `position: absolute`, yashil fon, oq matn.

```solution html
<style>
  .karta { position: relative; width: 200px; padding: 30px 14px 14px; border: 1px solid #cbd5e1; border-radius: 8px; }
  .belgi { position: absolute; top: 8px; right: 8px; background: #16a34a; color: white; padding: 2px 8px; border-radius: 4px; font-size: 12px; }
</style>
<div class="karta">
  <span class="belgi">Yangi</span>
  <strong>Python kursi</strong>
  <p>22 ta dars</p>
</div>
```

### 3. Yopishqoq jadval sarlavhasi · O'rtacha

Balandligi 160px, ichi aylantiriladigan div yasang. Ichida 10 qatorli jadval bo'lsin; jadval sarlavhasi (`th`) surilganda tepada yopishib qolsin (`position: sticky; top: 0`) va to'q fonli bo'lsin.

```solution html
<style>
  .qobiq { height: 160px; overflow-y: auto; border: 1px solid #94a3b8; }
  table { border-collapse: collapse; width: 100%; }
  th { position: sticky; top: 0; background: #1e293b; color: white; padding: 6px; }
  td { padding: 6px; border-bottom: 1px solid #e2e8f0; }
</style>
<div class="qobiq">
  <table>
    <tr><th>№</th><th>Ism</th></tr>
    <tr><td>1</td><td>Aziza</td></tr>
    <tr><td>2</td><td>Bobur</td></tr>
    <tr><td>3</td><td>Dilnoza</td></tr>
    <tr><td>4</td><td>Jasur</td></tr>
    <tr><td>5</td><td>Malika</td></tr>
    <tr><td>6</td><td>Nodir</td></tr>
    <tr><td>7</td><td>Otabek</td></tr>
    <tr><td>8</td><td>Sardor</td></tr>
    <tr><td>9</td><td>Shahlo</td></tr>
    <tr><td>10</td><td>Zarina</td></tr>
  </table>
</div>
```

### 4. Ustma-ust kartalar · O'rtacha

Uchta rangli kartani ustma-ust (har biri oldingisidan 20px o'ngda va pastda) joylashtiring. Birinchi karta eng ustda bo'lsin (`z-index` bilan), oxirgisi eng ostida.

```solution html
<style>
  .stol { position: relative; height: 170px; }
  .k { position: absolute; width: 140px; height: 100px; border-radius: 10px; padding: 8px; color: white; font-family: Arial; }
  .k1 { top: 0; left: 0; background: #7c3aed; z-index: 3; }
  .k2 { top: 20px; left: 20px; background: #db2777; z-index: 2; }
  .k3 { top: 40px; left: 40px; background: #ea580c; z-index: 1; }
</style>
<div class="stol">
  <div class="k k1">1 — ustda</div>
  <div class="k k2">2</div>
  <div class="k k3">3 — ostida</div>
</div>
```

### 5. Rasm ustidagi yozuv paneli · Qiyin

320px kenglikdagi rasm-karta yasang (`manzara.svg`). Rasmning pastki qismida butun kenglikdagi yarim shaffof qora panel bo'lsin (absolute, `bottom: 0; left: 0; right: 0`), ichida sarlavha va izoh. O'ng yuqori burchakda doira shaklidagi «♥» belgisi (absolute, 36×36px, oq fon). Belgi panel ustida bo'lishi uchun `z-index` bering.

```solution html
<style>
  .rasm-karta { position: relative; width: 320px; font-family: Arial; }
  .rasm-karta img { display: block; width: 100%; border-radius: 10px; }
  .panel {
    position: absolute;
    left: 0;
    right: 0;
    bottom: 0;
    padding: 10px 12px;
    background: rgba(0, 0, 0, 0.55);
    color: white;
    border-radius: 0 0 10px 10px;
  }
  .panel h3 { margin: 0 0 2px; font-size: 17px; }
  .panel p { margin: 0; font-size: 13px; }
  .yurak {
    position: absolute;
    top: 10px;
    right: 10px;
    z-index: 2;
    width: 36px;
    height: 36px;
    border-radius: 50%;
    background: white;
    color: #e11d48;
    text-align: center;
    line-height: 36px;
  }
</style>
<div class="rasm-karta">
  <img src="/static/img/frontend/manzara.svg" alt="Tog'lar va quyosh">
  <span class="yurak">♥</span>
  <div class="panel">
    <h3>Chimyon tog'lari</h3>
    <p>Toshkentdan 80 km</p>
  </div>
</div>
```
