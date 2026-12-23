---
title: CSS chegara (border) — uslub, qalinlik, rang va yumaloq burchak
part: asoslar
summary: border-style qiymatlari; border-width; border-color; har bir tomon alohida (border-top va boshqalar); 1–4 qiymatli yozuv; border qisqa yozuvi; border-radius
minutes: 25
w3s: css_border css_border_width css_border_color css_border_sides css_border_shorthand css_border_rounded
---

Chegara (border) — element atrofidagi chiziq. U paddingdan tashqarida, margindan ichkarida turadi. Chegaraning uchta asosiy belgisi bor: uslubi (qanday chiziq), qalinligi va rangi.

## Qoidalar

1. `border-style` **majburiy**: u berilmasa chegara umuman ko'rinmaydi, hatto qalinlik va rang yozilgan bo'lsa ham.
2. Uslublar: `solid` (yaxlit), `dashed` (shtrix), `dotted` (nuqta), `double` (qo'sh), `groove`, `ridge`, `inset`, `outset`, `none`, `hidden`.
3. `border-width` — qalinlik: `px` bilan (`3px`) yoki so'z bilan (`thin`, `medium`, `thick`).
4. `border-color` — rang. Berilmasa, chegara element matni rangini (`color`) oladi.
5. Bir xususiyatga 1–4 qiymat berish mumkin: 1 ta — hamma tomon; 2 ta — tepa-past, o'ng-chap; 3 ta — tepa, o'ng-chap, past; 4 ta — tepa, o'ng, past, chap (soat mili bo'yicha).
6. Har tomon alohida: `border-top`, `border-right`, `border-bottom`, `border-left`.
7. Qisqa yozuv: `border: 2px solid red;` — qalinlik, uslub, rang. Uslub shart, qolgani ixtiyoriy.
8. `border-radius` burchaklarni yumaloqlaydi: `8px`, `50%` (kvadratdan doira).

## Chegara uslublari

```html
<style>
  p { padding: 6px; border-width: 4px; border-color: #2563eb; }
</style>
<p style="border-style: solid;">solid — yaxlit chiziq</p>
<p style="border-style: dashed;">dashed — shtrix</p>
<p style="border-style: dotted;">dotted — nuqtalar</p>
<p style="border-style: double;">double — qo'sh chiziq</p>
<p style="border-style: groove;">groove — o'yilgan</p>
<p style="border-style: ridge;">ridge — bo'rtib chiqqan</p>
<p style="border-style: inset;">inset — ichkariga botgan</p>
<p style="border-style: outset;">outset — tashqariga chiqqan</p>
<p style="border-style: none;">none — chegara yo'q</p>
<p style="border-style: solid dashed dotted double;">to'rt tomon — to'rt xil uslub</p>
```

* hamma paragraflarda qalinlik 4px va rang ko'k, lekin uslub har xil;
* `groove`, `ridge`, `inset`, `outset` — 3D ko'rinish, rangni och-to'q qilib chizadi;
* oxirgi qatorda 4 qiymat: tepa — `solid`, o'ng — `dashed`, past — `dotted`, chap — `double`.

## Qalinlik va rang

```html
<style>
  .q { border-style: solid; padding: 6px; margin: 6px 0; }
</style>
<p class="q" style="border-width: 1px;">1px</p>
<p class="q" style="border-width: thick;">thick — qalin</p>
<p class="q" style="border-width: 2px 10px;">2px 10px — tepa/past 2px, o'ng/chap 10px</p>
<p class="q" style="border-color: red;">border-color: red</p>
<p class="q" style="border-color: red green blue orange;">4 tomon — 4 rang</p>
<p class="q" style="color: purple;">border-color yo'q — matn rangini oldi (binafsha)</p>
```

* `thin`, `medium`, `thick` so'zlari aniq son bermaydi — brauzer o'zi tanlaydi. Aniq o'lcham kerak bo'lsa `px` yozing;
* `2px 10px` — ikki qiymat: birinchisi tepa va past, ikkinchisi o'ng va chap tomonga;
* oxirgi paragrafda rang yozilmagan, shuning uchun chegara `color: purple` ni oldi.

### Faqat bitta tomon

```html
<style>
  .ost { border-bottom: 3px solid #f59e0b; padding-bottom: 4px; }
  .chap { border-left: 6px solid #16a34a; background: #f0fdf4; padding: 8px 12px; }
  .ust { border-top: 2px dashed #94a3b8; padding-top: 8px; }
</style>
<h2 class="ost">Faqat pastki chiziq — sarlavha ostidagi chiziq</h2>
<p class="chap">Chap tomonda qalin yashil chiziq — eslatma bloki.</p>
<p class="ust">Faqat tepada shtrix chiziq — bo'limni ajratish.</p>
```

Uzun yozuvda ham har tomonning alohida xususiyati bor: `border-top-style`, `border-left-color`, `border-bottom-width` va hokazo.

## Qisqa yozuv

```css
p {
  border-width: 3px;
  border-style: solid;
  border-color: teal;
}
/* aynan shu: */
p { border: 3px solid teal; }
```

```html
<style>
  .a { border: 3px solid teal; padding: 6px; }
  .b { border: dotted; padding: 6px; }
  .c { border: 2px solid #cbd5e1; border-left: 5px solid #dc2626; padding: 6px; }
</style>
<p class="a">3px solid teal</p>
<p class="b">faqat uslub — qalinlik medium, rang matn rangi</p>
<p class="c">avval hamma tomon, keyin chap tomon qayta yozildi</p>
```

* `.b` da faqat uslub berildi — chegara baribir chiqdi, chunki uslub majburiy qism;
* `.c` da tartib muhim: avval `border` hamma tomonni kulrang qildi, keyin `border-left` faqat chap tomonni qizilga almashtirdi. Teskari yozilsa, `border` chap tomonni ham qayta kulrang qilardi.

## Yumaloq burchaklar

```html
<style>
  .y { border: 2px solid #7c3aed; padding: 10px; margin: 8px 0; }
</style>
<div class="y" style="border-radius: 5px;">border-radius: 5px</div>
<div class="y" style="border-radius: 16px;">border-radius: 16px</div>
<div class="y" style="border-radius: 30px 0;">30px 0 — chap-yuqori va o'ng-past yumaloq</div>
<div class="y" style="width: 80px; height: 80px; padding: 0; border-radius: 50%; background: #ede9fe;"></div>
```

* `border-radius` chegarasiz ham ishlaydi — fon rangi yumaloqlanadi;
* kvadrat elementga `50%` berilsa doira chiqadi;
* 4 qiymat tartibi: chap-yuqori, o'ng-yuqori, o'ng-past, chap-past.

## Nima qilish kerak

1. Chegarani doim qisqa yozuv bilan boshlang: `border: 1px solid #cbd5e1;`.
2. Chegara ko'rinmasa, birinchi navbatda uslub yozilganini tekshiring.
3. Sarlavha ostidagi chiziq uchun butun chegara emas, `border-bottom` ishlating.
4. Kartalar va tugmalarga `border-radius` bering — 4–12px eng ko'p ishlatiladi.
5. **F12** → Elements → Styles da `border` qiymatini o'zgartirib, natijani darhol ko'ring.

## O'zingizni tekshiring

```quiz
? Chegara ko'rinishi uchun qaysi xususiyat albatta kerak?
- `border-width`
- `border-color`
+ `border-style`
- `border-radius`

? `border-width: 5px 20px;` nimani bildiradi?
- Tepa 5px, qolgani 20px
+ Tepa va past 5px, o'ng va chap 20px
- Chap 5px, o'ng 20px
- Ichki 5px, tashqi 20px

? `border-color` berilmasa, chegara qaysi rangni oladi?
- Qora rangni
- Fon rangini
+ Elementning `color` rangini
- Chegara chiqmaydi

? Qaysi qoida faqat pastki chegarani chizadi?
- `border: bottom 2px solid;`
+ `border-bottom: 2px solid black;`
- `border-style: bottom;`
- `border-down: 2px solid black;`

? `border-style: solid dashed dotted double;` da chap tomon qaysi uslubda?
- solid
- dashed
- dotted
+ double

? Kvadrat elementni doira qilish uchun?
- `border-radius: 100px 0;`
+ `border-radius: 50%;`
- `border-style: circle;`
- `border: round;`
```

## Topshiriqlar

### 1. Uch xil chegara · Oson

Uchta paragraf yozing: birinchisi 2px yaxlit qizil, ikkinchisi 3px shtrix ko'k, uchinchisi 4px nuqtali yashil chegara bilan. Har birida 8px padding.

```solution html
<style>
  p { padding: 8px; }
</style>
<p style="border: 2px solid red;">Yaxlit qizil</p>
<p style="border: 3px dashed blue;">Shtrix ko'k</p>
<p style="border: 4px dotted green;">Nuqtali yashil</p>
```

### 2. Sarlavha osti chizig'i · Oson

`h2` ga faqat pastki chegara bering: 3px, yaxlit, rangi `#f97316`. Matn va chiziq orasida 6px masofa bo'lsin.

```solution html
<style>
  h2 { border-bottom: 3px solid #f97316; padding-bottom: 6px; }
</style>
<h2>Bugungi yangiliklar</h2>
```

### 3. Eslatma bloklari · O'rtacha

Ikkita blok yozing (`class` bilan): `.maslahat` — chapda 5px yashil chiziq, fon `#f0fdf4`; `.diqqat` — chapda 5px qizil chiziq, fon `#fef2f2`. Ikkalasining qolgan tomonlarida 1px och kulrang chegara, o'ng burchaklari 8px yumaloq.

```solution html
<style>
  .eslatma {
    border: 1px solid #e2e8f0;
    border-radius: 0 8px 8px 0;
    padding: 10px 14px;
    margin-bottom: 8px;
  }
  .maslahat { border-left: 5px solid #16a34a; background: #f0fdf4; }
  .diqqat { border-left: 5px solid #dc2626; background: #fef2f2; }
</style>
<div class="eslatma maslahat">Maslahat: har kuni 20 daqiqa mashq qiling.</div>
<div class="eslatma diqqat">Diqqat: faylni saqlashni unutmang.</div>
```

### 4. Profil rasmi · O'rtacha

`/static/img/frontend/avatar.svg` rasmini 100×100 o'lchamda doira shaklida chiqaring, atrofida 4px oq chegara bo'lsin. Uning tashqarisida 2px ko'k halqa chiqishi uchun rasmni ko'k chegarali, doira shaklidagi div ichiga qo'ying.

```solution html
<style>
  .halqa { display: inline-block; border: 2px solid #2563eb; border-radius: 50%; }
  .halqa img { display: block; width: 100px; height: 100px; border: 4px solid white; border-radius: 50%; }
</style>
<div class="halqa">
  <img src="/static/img/frontend/avatar.svg" alt="Profil rasmi">
</div>
```

### 5. Chipta · Qiyin

Chipta shaklidagi blok yasang: o'lchami 280×120px, fon `#fff7ed`, 2px shtrix to'q sariq (`#ea580c`) chegara, burchaklar 14px yumaloq. Ichida chapda qalin sarlavha, o'ngda esa vertikal shtrix chiziq bilan ajratilgan «№ 0425» yozuvi bo'lsin (o'ng qism — chegarasi faqat chapda bo'lgan blok).

```solution html
<style>
  .chipta {
    width: 280px;
    height: 120px;
    display: flex;
    background: #fff7ed;
    border: 2px dashed #ea580c;
    border-radius: 14px;
  }
  .chipta .asosiy { flex: 1; padding: 14px; }
  .chipta .raqam {
    width: 80px;
    border-left: 2px dashed #ea580c;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: bold;
    color: #ea580c;
  }
</style>
<div class="chipta">
  <div class="asosiy"><strong>Kino kechasi</strong><p>Shanba, 19:00</p></div>
  <div class="raqam">№ 0425</div>
</div>
```
