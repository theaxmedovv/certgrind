---
title: CSS fon — rang, rasm, takrorlanish va qisqa yozuv
part: asoslar
summary: background-color, opacity va shaffof fon farqi; background-image; background-repeat; background-position; background-attachment (fixed, scroll); background qisqa yozuvi va qiymatlar tartibi
minutes: 25
w3s: css_background css_background_image css_background_repeat css_background_attachment css_background_shorthand
---

Har bir HTML elementning orqa qismi — foni bor. Fonga rang ham, rasm ham berish mumkin. Rasm takrorlanadimi, qayerda turadimi, sahifa bilan birga suriladimi — bularning hammasini alohida xususiyatlar boshqaradi.

## Qoidalar

1. `background-color` — elementning fon rangi. Hamma elementga beriladi: `body`, `div`, `p`, `h1`, `span` va hokazo.
2. `opacity` butun elementni (matni bilan birga) shaffof qiladi. Faqat fonni shaffof qilish uchun rangni `rgba()` bilan yozing.
3. `background-image: url("rasm.svg")` — fonga rasm qo'yadi. Rasm standart holatda **ikki tomonga takrorlanadi**.
4. `background-repeat` takrorlanishni boshqaradi: `repeat`, `repeat-x` (faqat gorizontal), `repeat-y` (faqat vertikal), `no-repeat`.
5. `background-position` rasm joyini beradi: `right top`, `center`, `20px 40px` (chapdan, tepadan).
6. `background-attachment: fixed` — sahifa surilganda rasm joyida qoladi; `scroll` (standart) — element bilan birga suriladi.
7. Qisqa yozuv `background` hammasini bitta qatorda beradi. Tartib: rang, rasm, takrorlanish, biriktirish, joy. Ba'zi qiymatlarni tashlab ketish mumkin.

## Fon rangi

```html
<style>
  body { background-color: #f1f5f9; font-family: Arial; }
  h2 { background-color: #2563eb; color: white; padding: 8px; }
  div { background-color: #fde68a; padding: 10px; }
  p { background-color: #fecaca; }
</style>
<h2>Sarlavha foni — ko'k</h2>
<div>
  Div foni — sariq.
  <p>Div ichidagi paragrafning o'z foni — pushti.</p>
</div>
```

* `body` foni butun sahifani bo'yadi;
* ichkaridagi element o'z foniga ega bo'lsa, ota-elementning foni uning ostida ko'rinmaydi;
* fon `padding` qismini ham qoplaydi, shuning uchun sarlavhada matn atrofida ham ko'k joy bor.

### opacity va rgba farqi

```html
<style>
  .blok { background-color: rgb(37, 99, 235); color: white; padding: 10px; margin: 6px 0; }
  .op { opacity: 0.4; }
  .rgba { background-color: rgba(37, 99, 235, 0.4); }
</style>
<div style="background-color: #fef3c7; padding: 8px;">
  <div class="blok">opacity yo'q — oddiy blok</div>
  <div class="blok op">opacity: 0.4 — matn ham xira bo'ldi</div>
  <div class="blok rgba">rgba(..., 0.4) — faqat fon shaffof, matn aniq</div>
</div>
```

* `opacity: 0.4` elementni **butunligicha** 40% ko'rinadigan qildi — matn ham o'qilishi qiyin;
* `rgba` faqat **fon rangini** shaffof qildi — matn to'liq oq qoldi. Odatda aynan shu kerak bo'ladi.

## Fon rasmi va takrorlanish

```html
<style>
  .r { height: 110px; margin-bottom: 8px; border: 1px solid #94a3b8;
       background-image: url("/static/img/frontend/olma.svg"); background-size: 50px; }
  .x { background-repeat: repeat-x; }
  .y { background-repeat: repeat-y; }
  .yoq { background-repeat: no-repeat; }
</style>
<div class="r">repeat (standart) — ikki tomonga takrorlanadi</div>
<div class="r x">repeat-x — faqat gorizontal qator</div>
<div class="r y">repeat-y — faqat vertikal ustun</div>
<div class="r yoq">no-repeat — bitta rasm</div>
```

* `background-size: 50px` — rasmni kichikroq qilish uchun qo'yildi (bu xususiyat 34-darsda batafsil);
* `repeat-x` — rasm faqat chapdan o'ngga takrorlanadi, `repeat-y` — faqat tepadan pastga;
* `no-repeat` — rasm bir marta, chap yuqori burchakda chiqadi.

### Rasm joyi

```html
<style>
  .j { height: 120px; border: 1px solid #94a3b8; margin-bottom: 8px; padding: 6px;
       background-image: url("/static/img/frontend/olma.svg");
       background-repeat: no-repeat; background-size: 60px; }
</style>
<div class="j" style="background-position: right top;">right top — o'ng yuqori burchak</div>
<div class="j" style="background-position: center;">center — o'rtada</div>
<div class="j" style="background-position: 40px 30px;">40px 30px — chapdan 40px, tepadan 30px</div>
```

Birinchi qiymat — gorizontal joy (`left`, `center`, `right` yoki son), ikkinchisi — vertikal (`top`, `center`, `bottom` yoki son).

## Fon biriktirish

```html
<style>
  .oyna { height: 160px; overflow: auto; border: 2px solid #334155; }
  .ichi { height: 500px; padding: 10px; background-image: url("/static/img/frontend/olma.svg");
          background-repeat: no-repeat; background-size: 70px; background-position: right 10px top 10px; }
  .scroll { background-attachment: scroll; }
  .local { background-attachment: local; }
</style>
<p>Ikkala oynani ham pastga suring:</p>
<div class="oyna"><div class="ichi scroll">scroll — rasm bloki bilan birga turadi</div></div>
<div class="oyna" style="margin-top: 8px;"><div class="ichi local">local — rasm ichidagi matn bilan birga suriladi</div></div>
```

* `scroll` (standart) — rasm elementga yopishgan, sahifa surilsa element bilan birga ketadi;
* `fixed` — rasm brauzer oynasiga yopishadi: sahifa surilganda ham ekranda bir joyda turadi. Butun sahifa fonida ishlatiladi: `body { background-attachment: fixed; }`;
* `local` — rasm element **ichidagi** kontent bilan birga suriladi.

## Qisqa yozuv

Besh qatorni:

```css
body {
  background-color: #ffffff;
  background-image: url("manzara.svg");
  background-repeat: no-repeat;
  background-attachment: fixed;
  background-position: right top;
}
```

bitta qatorga yozish mumkin:

```css
body {
  background: #ffffff url("manzara.svg") no-repeat fixed right top;
}
```

```html
<style>
  .k { height: 140px; padding: 10px; color: white;
       background: #0f172a url("/static/img/frontend/olma.svg") no-repeat right 20px center / 80px; }
</style>
<div class="k">To'q fon rangi + o'ngda bitta olma — hammasi bitta background qatorida</div>
```

* qisqa yozuvda berilmagan qiymat **standart holatga qaytadi**. Masalan, `background: red;` oldin berilgan rasmni ham o'chiradi;
* `/ 80px` — joydan keyin `/` bilan rasm o'lchami beriladi.

## Nima qilish kerak

1. `body` ga och fon rangi bering, sarlavha va bloklarga alohida ranglar qo'ying.
2. Shaffof fon kerak bo'lsa `opacity` emas, `rgba()` ishlating — matn aniq qoladi.
3. Fon rasmini qo'yganda doim `background-repeat` ni aniq yozing: takrorlanish kerakmi yoki yo'qmi.
4. Rasm ustidagi matn o'qilishi uchun rasm bilan birga fon rangini ham bering (rasm yuklanmasa rang ko'rinadi).
5. Ko'p qatorli fon xususiyatlarini oxirida `background` qisqa yozuviga aylantiring.

## O'zingizni tekshiring

```quiz
? Fon rasmi standart holatda qanday ko'rinadi?
- Bir marta, markazda
+ Gorizontal va vertikal takrorlanadi
- Faqat gorizontal takrorlanadi
- Elementni to'liq qoplab cho'ziladi

? Rasm faqat chapdan o'ngga takrorlanishi uchun nima yoziladi?
- `background-repeat: repeat-y;`
+ `background-repeat: repeat-x;`
- `background-repeat: no-repeat;`
- `background-position: x;`

? Matnni xiralashtirmasdan faqat fonni shaffof qilish uchun nima ishlatiladi?
- `opacity: 0.5;`
+ `background-color: rgba(0, 0, 0, 0.5);`
- `visibility: hidden;`
- `background-opacity: 0.5;`

? Sahifa surilganda ham fon rasmi ekranda bir joyda turishi uchun?
- `background-attachment: scroll;`
- `background-position: fixed;`
+ `background-attachment: fixed;`
- `background-repeat: fixed;`

? Quyidagi qoidadan keyin elementda fon rasmi qoladimi?
| .a { background-image: url("olma.svg"); }
| .a { background: yellow; }
- Ha, rasm sariq fon ustida qoladi
+ Yo'q, qisqa yozuv rasmni standart holatga (yo'q) qaytaradi
- Rasm takrorlanmaydigan bo'ladi
- Fon rangi berilmaydi
> Qisqa yozuvda berilmagan har bir qiymat standart holatga qaytadi.

? `background-position: right top;` rasmni qayerga qo'yadi?
- Chap pastki burchakka
+ O'ng yuqori burchakka
- Markazga
- O'ng pastki burchakka
```

## Topshiriqlar

### 1. Rangli bloklar · Oson

Sahifa foni `#f8fafc` bo'lsin. Uchta div yozing: fonlari `#bfdbfe`, `#bbf7d0`, `#fde68a`, har birida 12px padding va ichida matn.

```solution html
<style>
  body { background-color: #f8fafc; }
  .b { padding: 12px; margin-bottom: 6px; }
</style>
<div class="b" style="background-color: #bfdbfe;">Ko'k blok</div>
<div class="b" style="background-color: #bbf7d0;">Yashil blok</div>
<div class="b" style="background-color: #fde68a;">Sariq blok</div>
```

### 2. Bitta rasm burchakda · Oson

Balandligi 150px div yozing. Fon rasmi `/static/img/frontend/olma.svg`, takrorlanmasin, o'ng pastki burchakda tursin, o'lchami 60px.

```solution html
<style>
  .burchak {
    height: 150px;
    border: 1px solid #cbd5e1;
    background-image: url("/static/img/frontend/olma.svg");
    background-repeat: no-repeat;
    background-position: right bottom;
    background-size: 60px;
  }
</style>
<div class="burchak">Olma o'ng pastda</div>
```

### 3. Yarim shaffof yozuv · O'rtacha

Fon rasmi `/static/img/frontend/manzara.svg` bo'lgan, balandligi 200px div yasang (`background-size: cover`). Ichida pastda turgan matn bloki bo'lsin: fon `rgba(0, 0, 0, 0.55)`, matn oq, padding 10px. Matn xira bo'lmasin.

```solution html
<style>
  .rasm {
    height: 200px;
    background: #64748b url("/static/img/frontend/manzara.svg") no-repeat center / cover;
    display: flex;
    align-items: flex-end;
  }
  .yozuv { background-color: rgba(0, 0, 0, 0.55); color: white; padding: 10px; width: 100%; }
</style>
<div class="rasm">
  <div class="yozuv">Tog'lar — yarim shaffof fon ustida aniq matn</div>
</div>
```

### 4. Gorizontal chiziq-naqsh · O'rtacha

Sarlavha `h2` ostida olma rasmlaridan iborat bitta gorizontal qator bo'lsin: `background-repeat: repeat-x`, `background-position: left bottom`, rasm o'lchami 24px, sarlavhaning pastki paddingi 32px (rasmlar matn ostida ko'rinsin).

```solution html
<style>
  h2 {
    padding-bottom: 32px;
    background-image: url("/static/img/frontend/olma.svg");
    background-repeat: repeat-x;
    background-position: left bottom;
    background-size: 24px;
  }
</style>
<h2>Meva bozori</h2>
<p>Sarlavha ostida olmalar qatori.</p>
```

### 5. Qisqa yozuvga aylantirish · Qiyin

Quyidagi oltita qiymatni bitta `background` qatorida yozing va natijani tekshiring: rang `#1e293b`, rasm `manzara.svg` (`/static/img/frontend/` ichida), takrorlanmaydi, `scroll`, joyi `center`, o'lchami `contain`. Div balandligi 180px, ichida oq matn markazda.

```solution html
<style>
  .qisqa {
    height: 180px;
    color: white;
    background: #1e293b url("/static/img/frontend/manzara.svg") no-repeat scroll center / contain;
    display: flex;
    align-items: center;
    justify-content: center;
  }
</style>
<div class="qisqa">Hammasi bitta qatorda</div>
```
