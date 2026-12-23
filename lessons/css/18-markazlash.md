---
title: Markazlash — gorizontal va vertikal tekislash
part: joylashuv
summary: Blokni margin: auto bilan markazlash; matnni text-align: center bilan; rasmni markazlash; position va transform bilan markazlash; padding va line-height bilan vertikal markazlash; flexbox bilan ikki yo'nalishda markazlash; chap va o'ngga tekislash
minutes: 20
w3s: css_align css_align_horizontal css_align_vertical
---

«Elementni qanday qilib markazga qo'yaman?» — CSS o'rganayotganlarning eng ko'p beradigan savoli. Javob nimani markazlashga bog'liq: matnnimi, blok elementnimi, rasmnimi; gorizontal yoki vertikal yo'nalishdami. Bu darsda har bir holat uchun to'g'ri usul ko'rsatiladi.

## Qoidalar

1. **Matn** va qator ichidagi elementlar (`span`, `img`, `inline-block`) — ota-elementga `text-align: center`.
2. **Blok element** — unga `width` (yoki `max-width`) va `margin: 0 auto`. Kenglik berilmasa, blok butun qatorni egallaydi va markazlash ko'rinmaydi.
3. **Rasm** — uni blok qilib (`display: block`) `margin: 0 auto` berish yoki ota-elementga `text-align: center`.
4. Chapga/o'ngga tekislash: `margin-left: auto` (o'ngga suradi), `position: absolute; right: 0`, yoki `float`.
5. Vertikal markazlash, balandlik berilmagan bo'lsa — tepa va pastdan **teng padding**.
6. Bir qatorli matnni balandligi berilgan blokda — `line-height` ni blok balandligiga teng qilish.
7. Universal usul — **flexbox**: ota-elementga `display: flex; justify-content: center; align-items: center;` (ikki yo'nalishda markazlaydi).

## Gorizontal markazlash

```html
<style>
  .ota { background: #f1f5f9; padding: 8px; margin-bottom: 8px; }
  .matn { text-align: center; }
  .blok { width: 60%; margin: 0 auto; background: #bfdbfe; padding: 8px; }
  .rasm { display: block; width: 100px; margin: 0 auto; }
</style>
<div class="ota matn">text-align: center — matn markazda</div>
<div class="ota"><div class="blok">width: 60%; margin: 0 auto — blok markazda, matni chapda</div></div>
<div class="ota"><img class="rasm" src="/static/img/frontend/olma.svg" alt="Olma"></div>
```

* `text-align: center` faqat **ichidagi matnni** markazga qo'ydi;
* ko'k blok markazda turibdi, lekin ichidagi matn chapda — blokni markazlash va matnni markazlash ikki xil narsa;
* rasm odatda inline element, shuning uchun unga `display: block` berib, keyin `margin: 0 auto` qilindi.

### Chapga va o'ngga

```html
<style>
  .q { background: #f8fafc; border: 1px dashed #94a3b8; margin-bottom: 8px; padding: 6px; }
  .q div { width: 160px; padding: 6px; background: #fde68a; }
  .auto { margin-left: auto; }
  .ota-pos { position: relative; height: 50px; }
  .abs { position: absolute; right: 6px; top: 6px; }
</style>
<div class="q"><div class="auto">margin-left: auto — o'ngda</div></div>
<div class="q ota-pos"><div class="abs">position: absolute; right: 6px</div></div>
```

`position: absolute` ishlatsangiz, element oqimdan chiqadi va ota-element uning balandligini hisobga olmaydi — shuning uchun ota-elementga balandlik berildi.

## Vertikal markazlash

```html
<style>
  .v { background: #ede9fe; border: 2px solid #7c3aed; margin-bottom: 8px; text-align: center; }
  .pad { padding: 30px 0; }
  .lh { height: 80px; line-height: 80px; }
  .pos { position: relative; height: 110px; }
  .pos p { position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); margin: 0; }
</style>
<div class="v pad">padding: 30px 0 — tepa va past teng</div>
<div class="v lh">height va line-height: 80px — bir qatorli matn uchun</div>
<div class="v pos"><p>position + transform — markazda</p></div>
```

* **padding** usuli eng oddiy: balandlik kontentga qarab o'sadi, matn doim o'rtada;
* **line-height** faqat bitta qatorga yaraydi — matn ikki qatorga o'tsa, har qator 80px bo'lib, blokdan chiqib ketadi;
* **position + transform**: element chap-yuqori burchagi markazga qo'yiladi va o'z o'lchamining yarmicha orqaga suriladi.

## Flexbox bilan

```html
<style>
  .flex { display: flex; justify-content: center; align-items: center; height: 140px; background: #dcfce7; border: 2px solid #16a34a; }
  .flex div { padding: 10px 16px; background: white; border-radius: 8px; }
</style>
<div class="flex">
  <div>Ikki yo'nalishda markazda</div>
</div>
```

* `display: flex` — ota-element flex konteyner bo'ldi;
* `justify-content: center` — gorizontal markaz;
* `align-items: center` — vertikal markaz.

Flexbox 49–50-darslarda batafsil o'rganiladi, lekin bu uch qatorni hozirdan eslab qoling — ko'p holatda eng oson yo'l shu.

## Nima qilish kerak

1. Avval nimani markazlayotganingizni aniqlang: matnmi, blokmi, rasmmi.
2. Sahifa konteynerini `max-width` + `margin: 0 auto` bilan markazlang.
3. Tugma ichidagi matnni vertikal markazlash uchun balandlik emas, padding bering.
4. Bo'sh holat xabari, yuklanish belgisi kabi narsalarni flexbox bilan ikki yo'nalishda markazlang.
5. Markazlash ishlamasa: blokning kengligi berilganini va elementning `display` qiymatini tekshiring.

## O'zingizni tekshiring

```quiz
? Blok elementni gorizontal markazlash uchun nima kerak?
- Faqat `text-align: center;`
+ `width` va `margin: 0 auto;`
- `vertical-align: middle;`
- `float: center;`

? `text-align: center;` nimani markazlaydi?
+ Element ichidagi matn va qator ichidagi elementlarni
- Elementning o'zini sahifada
- Faqat rasmlarni
- Vertikal yo'nalishni

? Balandligi 60px blokda bitta qator matnni vertikal markazlash uchun oddiy usul?
- `vertical-align: middle;`
+ `line-height: 60px;`
- `margin: auto 0;`
- `text-align: middle;`

? Flexbox bilan ikki yo'nalishda markazlash uchun ota-elementga nima yoziladi?
- `display: flex; text-align: center;`
+ `display: flex; justify-content: center; align-items: center;`
- `display: block; margin: auto;`
- `position: center;`

? `float: center;` haqida qaysi gap to'g'ri?
- Elementni markazga qo'yadi
+ Bunday qiymat yo'q
- Faqat rasmlarda ishlaydi
- Matnni markazlaydi
```

## Topshiriqlar

### 1. Markazdagi sarlavha va rasm · Oson

Sarlavhani markazga qo'ying, ostida `olma.svg` rasmini 120px kenglikda blok qilib markazlang.

```solution html
<style>
  h2 { text-align: center; }
  img { display: block; width: 120px; margin: 0 auto; }
</style>
<h2>Olma</h2>
<img src="/static/img/frontend/olma.svg" alt="Olma">
```

### 2. Markazdagi forma bloki · Oson

Kengligi 280px, oq fonli, chegarali blokni kulrang sahifa markaziga gorizontal qo'ying. Ichidagi matn chapda qolsin.

```solution html
<style>
  body { background: #e2e8f0; }
  .blok { width: 280px; margin: 20px auto; padding: 16px; background: white; border: 1px solid #cbd5e1; }
</style>
<div class="blok">
  <p>Kirish uchun login va parolingizni yozing.</p>
</div>
```

### 3. Vertikal markaz — uch usul · O'rtacha

Uchta 100px balandlikdagi blok yozing va ichidagi bir qatorli matnni vertikal (va gorizontal) markazlang: birinchisida `line-height`, ikkinchisida padding (balandlikni bermasdan, jami 100px chiqadigan qilib, matn 20px qator balandligida), uchinchisida flexbox.

```solution html
<style>
  .b { background: #fef3c7; border: 1px solid #d97706; margin-bottom: 8px; text-align: center; }
  .lh { height: 100px; line-height: 100px; }
  .pad { padding: 40px 0; line-height: 20px; }
  .fx { height: 100px; display: flex; justify-content: center; align-items: center; }
</style>
<div class="b lh">line-height</div>
<div class="b pad">padding</div>
<div class="b fx">flexbox</div>
```

### 4. Nishon · O'rtacha

200×200px kvadrat ichida 60×60px doira bo'lsin — doira kvadratning aynan markazida (position + transform bilan). Kvadrat ham sahifada gorizontal markazda tursin.

```solution html
<style>
  .kvadrat { position: relative; width: 200px; height: 200px; margin: 0 auto; background: #fee2e2; border: 2px solid #dc2626; }
  .doira { position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%);
           width: 60px; height: 60px; border-radius: 50%; background: #dc2626; }
</style>
<div class="kvadrat"><div class="doira"></div></div>
```

### 5. Bo'sh savatcha ekrani · Qiyin

Balandligi 260px blok yasang, uning ichida hamma narsa ikki yo'nalishda markazda bo'lsin (flexbox, `flex-direction: column`): yuqorida 70px li olma rasmi, ostida «Savatcha bo'sh» sarlavhasi, ostida kulrang izoh va markazlangan havola-tugma. Blok kengligi ko'pi bilan 360px va sahifada gorizontal markazda.

```solution html
<style>
  .bosh {
    max-width: 360px;
    height: 260px;
    margin: 0 auto;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
    background: #f8fafc;
    border: 2px dashed #cbd5e1;
    border-radius: 12px;
    font-family: Arial;
  }
  .bosh img { width: 70px; }
  .bosh h3 { margin: 10px 0 4px; }
  .bosh p { margin: 0 0 12px; color: #64748b; }
  .bosh a { padding: 8px 16px; background: #16a34a; color: white; text-decoration: none; border-radius: 6px; }
</style>
<div class="bosh">
  <img src="/static/img/frontend/olma.svg" alt="">
  <h3>Savatcha bo'sh</h3>
  <p>Hali hech narsa tanlamadingiz.</p>
  <a href="#">Xaridni boshlash</a>
</div>
```
