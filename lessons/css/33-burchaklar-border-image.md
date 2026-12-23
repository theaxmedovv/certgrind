---
title: Yumaloq burchaklar va chegara rasmi (border-image)
part: advanced
summary: border-radius — 1, 2, 3 va 4 qiymat; har burchak alohida (border-top-left-radius); elliptik burchak (/ bilan); doira, kapsula, barg shakllari; border-image — rasm yoki gradientdan chegara; slice, width, repeat (stretch, repeat, round)
minutes: 25
w3s: css3_borders css3_border_images
---

5-darsda `border-radius` bilan burchaklarni yumaloqlashni ko'rgan edik. Bu darsda u chuqurroq o'rganiladi: har burchakka alohida qiymat, elliptik burchaklar va ular yordamida turli shakllar. Shuningdek, chegarani oddiy chiziq emas, rasm yoki gradient bilan chizadigan `border-image` xususiyati ko'rib chiqiladi.

## Qoidalar

1. `border-radius` chegarasiz ham ishlaydi: fon rangi yoki fon rasmi yumaloqlanadi.
2. Qiymatlar soni: 1 — hamma burchak; 2 — (chap-yuqori va o'ng-past), (o'ng-yuqori va chap-past); 3 — chap-yuqori, (o'ng-yuqori va chap-past), o'ng-past; 4 — chap-yuqori, o'ng-yuqori, o'ng-past, chap-past (soat mili bo'yicha).
3. Har burchak alohida: `border-top-left-radius`, `border-top-right-radius`, `border-bottom-right-radius`, `border-bottom-left-radius`.
4. Elliptik burchak: `border-radius: 50px / 20px;` — `/` dan oldin gorizontal, keyin vertikal radius.
5. `50%` — kvadratdan doira, to'rtburchakdan ellips; balandlikning yarmidan katta piksel qiymat (`999px`) — kapsula (pill) shakli.
6. `border-image: manba kesish / qalinlik takrorlash;` — chegarani rasm yoki gradientdan chizadi. U ishlashi uchun `border` (uslubi va qalinligi bilan) ham berilgan bo'lishi kerak.
7. `border-image-repeat`: `stretch` (cho'zish, standart), `repeat` (takrorlash, chetida kesiladi), `round` (takrorlash, butun sig'adigan qilib o'lchamini moslash).

## border-radius qiymatlari

```html
<style>
  .r { display: inline-block; width: 120px; height: 80px; margin: 6px; background: #8b5cf6; color: white;
       font: 12px Arial; padding: 8px; box-sizing: border-box; vertical-align: top; }
</style>
<div class="r" style="border-radius: 15px;">15px</div>
<div class="r" style="border-radius: 15px 50px;">15px 50px</div>
<div class="r" style="border-radius: 15px 50px 30px;">15px 50px 30px</div>
<div class="r" style="border-radius: 15px 50px 30px 5px;">15px 50px 30px 5px</div>
<div class="r" style="border-top-left-radius: 40px; border-bottom-right-radius: 40px;">faqat ikki burchak</div>
```

* 2 qiymat: diagonal juftlar bir xil — chap-yuqori va o'ng-past 15px, qolgan ikkitasi 50px;
* 4 qiymat soat mili bo'yicha chap-yuqoridan boshlanadi;
* alohida xususiyatlar bilan faqat kerakli burchaklarni yumaloqlash mumkin.

## Elliptik burchaklar va shakllar

```html
<style>
  .sh { display: inline-block; margin: 8px; background: #f97316; color: white; font: 12px Arial; text-align: center; vertical-align: middle; }
  .doira { width: 80px; height: 80px; line-height: 80px; border-radius: 50%; }
  .ellips { width: 140px; height: 80px; line-height: 80px; border-radius: 50%; }
  .kapsula { padding: 8px 22px; border-radius: 999px; }
  .elliptik { width: 140px; height: 80px; line-height: 80px; border-radius: 60px / 25px; }
  .barg { width: 80px; height: 80px; border-radius: 0 50%; background: #16a34a; }
  .tomchi { width: 70px; height: 70px; border-radius: 0 50% 50% 50%; background: #0ea5e9; }
</style>
<div class="sh doira">doira</div>
<div class="sh ellips">ellips</div>
<div class="sh kapsula">kapsula</div>
<div class="sh elliptik">60px / 25px</div>
<div class="sh barg"></div>
<div class="sh tomchi"></div>
```

* `50%` kvadratdan doira, to'rtburchakdan ellips yasadi;
* `999px` — kapsula: har qanday kenglikda ikki cheti yarim doira;
* `60px / 25px` — burchaklar cho'zilgan ellips bo'lagi;
* `0 50%` — barg, `0 50% 50% 50%` — tomchi: bitta burchak o'tkir qoldi.

## border-image

```html
<style>
  .bi { padding: 14px; margin: 10px 0; font: 15px Arial; }
  .grad { border: 8px solid; border-image: linear-gradient(90deg, #f97316, #db2777, #7c3aed) 1; }
  .grad-ust { border-top: 6px solid; border-image: linear-gradient(90deg, #22c55e, #0ea5e9) 1; }
  .kvadrat { border: 12px solid; border-image: repeating-linear-gradient(45deg, #0f172a 0 6px, #facc15 6px 12px) 12; }
</style>
<div class="bi grad">Gradient chegara — 8px</div>
<div class="bi grad-ust">Faqat tepada gradient chiziq</div>
<div class="bi kvadrat">Ogohlantirish lentasiga o'xshash chegara</div>
```

* `border: 8px solid;` — chegara qalinligi va uslubi; `border-image` uning rangini gradient bilan almashtirdi;
* gradientdan keyingi `1` — kesish (slice) qiymati, gradient uchun odatda `1` yoziladi;
* `border-image` bilan `border-radius` ishlamaydi — yumaloq gradient chegara kerak bo'lsa, boshqa usul (fon qatlamlari) ishlatiladi.

### Rasm bilan: slice va repeat

```html
<style>
  .ramka { width: 220px; padding: 10px; margin: 8px 0; text-align: center; font: 14px Arial;
           border: 20px solid transparent; border-image-source: url("/static/img/frontend/olma.svg"); border-image-slice: 30%; }
  .stretch { border-image-repeat: stretch; }
  .repeat { border-image-repeat: repeat; }
  .round { border-image-repeat: round; }
</style>
<div class="ramka stretch">stretch — cho'zildi</div>
<div class="ramka repeat">repeat — takrorlandi</div>
<div class="ramka round">round — butun sig'di</div>
```

`border-image-slice: 30%` rasmni to'qqiz bo'lakka bo'ladi: to'rt burchak (burchaklarga qo'yiladi), to'rt chet (chegaralar bo'ylab cho'ziladi yoki takrorlanadi) va o'rta (standartda tashlab yuboriladi). Qisqa yozuv: `border-image: url("ramka.svg") 30% round;`.

## Nima qilish kerak

1. Kartalar, tugmalar va rasmlarga bir xil `border-radius` qiymatini bering — sayt yaxlit ko'rinadi.
2. Profil rasmlarini `border-radius: 50%` bilan doira qiling (rasm kvadrat bo'lishi kerak).
3. Teglar va kichik tugmalar uchun `border-radius: 999px` (kapsula) ishlating.
4. Diqqatni tortadigan blok uchun gradient chegara (`border-image: linear-gradient(...) 1`) sinab ko'ring.
5. `border-image` ishlamasa, `border` uslubi va qalinligi berilganini tekshiring.

## O'zingizni tekshiring

```quiz
? `border-radius: 10px 30px;` da o'ng-yuqori burchak necha?
- 10px
+ 30px
- 0
- 20px

? Kvadrat elementni doira qilish uchun?
- `border-radius: 100%;` ning o'zi doim kerak
+ `border-radius: 50%;`
- `border-radius: circle;`
- `border-shape: round;`

? `border-radius: 50px / 20px;` nima?
- Ikki burchak 50px, ikkitasi 20px
+ Elliptik burchaklar: gorizontal 50px, vertikal 20px
- Chegara 50px, radius 20px
- Xato yozuv

? `border-image` ishlashi uchun yana nima kerak?
- `border-radius`
+ `border` (uslub va qalinlik bilan)
- `background-image`
- `outline`

? Chegara rasmini butun bo'laklar sig'adigan qilib takrorlash uchun?
- `border-image-repeat: stretch;`
- `border-image-repeat: repeat;`
+ `border-image-repeat: round;`
- `border-image-repeat: space-none;`
```

## Topshiriqlar

### 1. Har xil burchaklar · Oson

To'rtta 100×70px blok yozing: `border-radius` lari `8px`, `0 20px`, `30px 0 30px 0` va `50%`.

```solution html
<style>
  .b { display: inline-block; width: 100px; height: 70px; margin: 6px; background: #0ea5e9; }
</style>
<div class="b" style="border-radius: 8px;"></div>
<div class="b" style="border-radius: 0 20px;"></div>
<div class="b" style="border-radius: 30px 0 30px 0;"></div>
<div class="b" style="border-radius: 50%;"></div>
```

### 2. Kapsula teglar · Oson

Uchta kapsula shaklidagi tegni yozing: padding 4px 14px, `border-radius: 999px`, och fon va 1px chegara.

```solution html
<style>
  .teg { display: inline-block; padding: 4px 14px; border-radius: 999px; background: #f0fdf4; border: 1px solid #86efac; color: #166534; margin-right: 6px; }
</style>
<span class="teg">Yangi</span>
<span class="teg">Bepul</span>
<span class="teg">Boshlovchilar</span>
```

### 3. Xabar pufakchalari · O'rtacha

Chatdagi kabi ikki xabar pufakchasi yasang: kiruvchi — kulrang, chapda, chap-past burchagi o'tkir (`16px 16px 16px 0`); chiquvchi — ko'k, o'ngda (`margin-left: auto`), o'ng-past burchagi o'tkir. Kengligi `max-width: 70%`.

```solution html
<style>
  .chat { display: flex; flex-direction: column; gap: 6px; width: 300px; font-family: Arial; }
  .xabar { max-width: 70%; padding: 8px 12px; }
  .kiruvchi { background: #e2e8f0; border-radius: 16px 16px 16px 0; }
  .chiquvchi { margin-left: auto; background: #2563eb; color: white; border-radius: 16px 16px 0 16px; }
</style>
<div class="chat">
  <div class="xabar kiruvchi">Salom! Dars soat nechada?</div>
  <div class="xabar chiquvchi">Soat 14:00 da</div>
</div>
```

### 4. Gradient chegarali karta · O'rtacha

Kartaga 4px li gradient chegara bering (to'q sariqdan binafshaga, 135 daraja), ichida sarlavha va matn, padding 16px.

```solution html
<style>
  .karta { padding: 16px; border: 4px solid; border-image: linear-gradient(135deg, #f97316, #7c3aed) 1; font-family: Arial; }
</style>
<div class="karta">
  <h3>Premium kurs</h3>
  <p>Gradient chegara kartani ajratib turadi.</p>
</div>
```

### 5. Shakllar to'plami · Qiyin

Faqat `border-radius` bilan beshta shakl yasang va har birining ostiga nomini yozing: doira (80×80), ellips (140×80), barg (`0 50%`), tomchi (bitta burchak o'tkir) va «tuxum» (`50% 50% 50% 50% / 60% 60% 40% 40%`, 80×100). Shakllar flex qatorda, orasida 16px, nomlar markazda.

```solution html
<style>
  .shakllar { display: flex; flex-wrap: wrap; gap: 16px; align-items: flex-end; font: 13px Arial; text-align: center; }
  .shakl { margin: 0 auto 6px; background: #f43f5e; }
  .doira { width: 80px; height: 80px; border-radius: 50%; }
  .ellips { width: 140px; height: 80px; border-radius: 50%; }
  .barg { width: 80px; height: 80px; border-radius: 0 50%; background: #16a34a; }
  .tomchi { width: 80px; height: 80px; border-radius: 0 50% 50% 50%; background: #0ea5e9; }
  .tuxum { width: 80px; height: 100px; border-radius: 50% 50% 50% 50% / 60% 60% 40% 40%; background: #fbbf24; }
</style>
<div class="shakllar">
  <div><div class="shakl doira"></div>Doira</div>
  <div><div class="shakl ellips"></div>Ellips</div>
  <div><div class="shakl barg"></div>Barg</div>
  <div><div class="shakl tomchi"></div>Tomchi</div>
  <div><div class="shakl tuxum"></div>Tuxum</div>
</div>
```
