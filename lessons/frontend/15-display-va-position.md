---
title: display va position
part: css-joylashuv
summary: block, inline, inline-block va none; elementni yashirish; position — relative, absolute, fixed, sticky; z-index va overflow
minutes: 30
---

Endi elementlarning **sahifadagi o'rni** bilan ishlaymiz. Nega `<div>` yangi qatordan boshlanadi-yu, `<span>` yo'q? Qanday qilib belgini rasm burchagiga «yopishtirish» mumkin? Menyu qanday qilib sahifa aylantirilganda ham tepada qoladi? Bularning hammasi ikkita xususiyat — `display` va `position` bilan boshqariladi.

## Qoidalar

1. `display: block` — element yangi qatordan boshlanadi va butun kenglikni egallaydi. `display: inline` — matn ichida qatorga tizilib turadi, unga `width` va `height` ta'sir qilmaydi.
2. `display: inline-block` — qatorda turadi, lekin `width`, `height` va yuqori-pastki `margin` ishlaydi.
3. `display: none` elementni butunlay olib tashlaydi (joyi ham qolmaydi); `visibility: hidden` esa yashiradi, lekin joyini saqlaydi.
4. `position: relative` element joyini saqlagan holda uni siljitadi va ichidagi `absolute` bolalar uchun **tayanch** bo'ladi.
5. `position: absolute` elementni oqimdan chiqaradi va uni eng yaqin `position` berilgan ota-ona ichida `top/right/bottom/left` bilan joylaydi.
6. `fixed` — ekranga yopishadi, sahifa aylantirilsa ham joyida qoladi; `sticky` — o'z joyida turadi, aylantirilganda chegaraga yetsa yopishib qoladi.
7. `z-index` faqat `position` berilgan (static bo'lmagan) elementlarda ishlaydi: kattasi ustida turadi.
8. Mazmun qutiga sig'masa, `overflow` qaror qiladi: `visible` (chiqib ketadi), `hidden` (kesiladi), `auto` (kerak bo'lsa aylantirish chizig'i).

## display: block, inline, inline-block

Har bir tegning o'z standart `display` qiymati bor. `<div>`, `<p>`, `<h1>`, `<ul>` — **block**; `<span>`, `<a>`, `<strong>`, `<img>` — **inline**.

```html
<style>
  div, span { background-color: #fde68a; border: 2px solid #f59e0b; padding: 4px; }
  .ib { display: inline-block; width: 90px; text-align: center; }
</style>
<div>div — block</div>
<div>div — yana yangi qatordan</div>
<p>Matn ichida <span>span — inline</span> va <span>yana bitta</span> qatorda turadi.</p>
<span class="ib">inline-block</span>
<span class="ib">kenglik ishlaydi</span>
<span class="ib">qatorda</span>
```

`display` ni o'zgartirib, tegning xulqini almashtirish mumkin. Masalan, havolalarni tugma ko'rinishiga keltirish uchun `inline-block` qilinadi:

```html
<style>
  nav a { display: inline-block; padding: 8px 16px; background-color: #2563eb; color: white; text-decoration: none; border-radius: 6px; margin: 4px; }
  li.qator { display: inline; margin-right: 12px; }
</style>
<nav>
  <a href="#">Bosh sahifa</a>
  <a href="#">Darslar</a>
  <a href="#">Aloqa</a>
</nav>
<ul>
  <li class="qator">Ro'yxat bandlari</li>
  <li class="qator">bir qatorda</li>
</ul>
```

## Yashirish: display: none va visibility: hidden

```html
<style>
  .quti { display: inline-block; width: 70px; height: 50px; margin: 4px; background-color: #a7f3d0; text-align: center; line-height: 50px; }
  .yoq { display: none; }
  .korinmas { visibility: hidden; }
</style>
<p>display: none — B qutining joyi ham qolmadi:</p>
<div class="quti">A</div><div class="quti yoq">B</div><div class="quti">C</div>
<p>visibility: hidden — B ko'rinmaydi, lekin joyi bo'sh turibdi:</p>
<div class="quti">A</div><div class="quti korinmas">B</div><div class="quti">C</div>
```

## position: relative va absolute

Bu ikkisi deyarli doim **juft** ishlatiladi: ota-onaga `relative`, bolaga `absolute`. Shunda bola ota-ona qutisining burchaklariga nisbatan joylashadi:

```html
<style>
  .kartochka { position: relative; width: 220px; padding: 16px; border: 2px solid #ddd; border-radius: 10px; }
  .belgi { position: absolute; top: -10px; right: -10px; background-color: crimson; color: white; padding: 4px 10px; border-radius: 999px; font-size: 13px; }
  .siljigan { position: relative; left: 30px; background-color: #e0e7ff; }
</style>
<div class="kartochka">
  <span class="belgi">Yangi</span>
  <h3>Kitob</h3>
  <p>«Yangi» belgisi kartochka burchagiga absolute bilan yopishtirilgan.</p>
</div>
<p class="siljigan">relative + left: 30px — joyi saqlangan holda o'ngga siljidi.</p>
```

!!! warning "Tayanch qayerda?"
    Agar ota-onaga `position: relative` bermasangiz, `absolute` element butun sahifaning burchagiga uchib ketadi. Belgi kutilmagan joyda chiqsa — avval shuni tekshiring.

Rasm ustiga yozuv qo'yish ham shu usulda qilinadi:

```html
<style>
  figure { position: relative; width: 300px; margin: 0; }
  figure img { display: block; width: 100%; border-radius: 10px; }
  figcaption { position: absolute; left: 0; right: 0; bottom: 0; padding: 8px 12px; color: white; background-color: rgba(0, 0, 0, 0.55); border-radius: 0 0 10px 10px; }
</style>
<figure>
  <img src="/static/img/frontend/manzara.svg" alt="Tog'lar manzarasi">
  <figcaption>Chimyon tog'lari</figcaption>
</figure>
```

## fixed va sticky

`fixed` element ekranga mahkamlanadi — «Yuqoriga» tugmasi yoki chat belgisi shunday qilinadi. `sticky` esa o'z joyida turadi, faqat aylantirilganda chegaraga yetsa yopishadi. Quyidagi qutini aylantirib ko'ring — sarlavhalar tepaga yopishadi:

```html
<style>
  .oyna { height: 220px; overflow: auto; border: 2px solid #ccc; border-radius: 8px; font-family: Arial, sans-serif; }
  .oyna h4 { position: sticky; top: 0; margin: 0; padding: 6px 10px; background-color: #0f766e; color: white; }
  .oyna p { margin: 0; padding: 6px 10px; }
</style>
<div class="oyna">
  <h4>A harfi</h4>
  <p>Anor</p><p>Archa</p><p>Arslon</p><p>Ayiq</p>
  <h4>B harfi</h4>
  <p>Bodom</p><p>Bulut</p><p>Bo'ri</p><p>Burgut</p>
  <h4>D harfi</h4>
  <p>Daryo</p><p>Daraxt</p><p>Dengiz</p><p>Dutor</p>
</div>
```

`fixed` bilan yozilgan kod shunday ko'rinadi (uni oddiy sahifada sinab ko'ring):

```css
.yuqoriga {
  position: fixed;
  right: 20px;
  bottom: 20px;   /* ekranning pastki o'ng burchagida doim turadi */
}
```

## z-index: kim ustida?

Elementlar ustma-ust tushsa, odatda keyin yozilgani ustida turadi. `z-index` bu tartibni o'zgartiradi:

```html
<style>
  .sahna { position: relative; height: 150px; }
  .q { position: absolute; width: 100px; height: 100px; border-radius: 10px; color: white; font-weight: bold; padding: 8px; }
  .qizil { background-color: #ef4444; left: 0; top: 0; z-index: 3; }
  .yashil { background-color: #22c55e; left: 50px; top: 25px; z-index: 1; }
  .kok { background-color: #3b82f6; left: 100px; top: 50px; z-index: 2; }
</style>
<div class="sahna">
  <div class="q qizil">3</div>
  <div class="q yashil">1</div>
  <div class="q kok">2</div>
</div>
```

## overflow: sig'magan mazmun

```html
<style>
  .q { width: 160px; height: 60px; border: 2px solid #94a3b8; margin-bottom: 12px; font-size: 14px; }
  .h { overflow: hidden; }
  .a { overflow: auto; }
</style>
<div class="q">visible: bu matn juda uzun, u qutiga sig'maydi va pastga chiqib ketadi.</div>
<br>
<div class="q h">hidden: bu matn juda uzun, u qutiga sig'maydi va kesib tashlanadi.</div>
<div class="q a">auto: bu matn juda uzun, u qutiga sig'maydi, shuning uchun aylantirish chizig'i paydo bo'ladi.</div>
```

## Nima qilish kerak

1. Sahifangizdagi havolalardan menyu yasang: `nav a` ga `display: inline-block`, `padding` va fon bering.
2. Mahsulot yoki maqola kartochkasini yasang va unga `position: relative` bering.
3. Kartochka burchagiga `position: absolute` bilan «Yangi» belgisini joylashtiring.
4. Sahifa sarlavhasiga (`header`) `position: sticky; top: 0;` va fon bering — sahifani aylantirib tekshiring.
5. Ustma-ust tushgan elementlar bo'lsa, `z-index` bilan tartibini to'g'rilang.
6. Mazmuni ko'p qutiga balandlik berib, `overflow: auto` qo'shing.

## O'zingizni tekshiring

```quiz
? Qaysi teg standart holatda **inline**?
- `<div>`
- `<p>`
+ `<span>`
- `<section>`

? `display: inline` elementga nima ta'sir qilmaydi?
- `color`
+ `width` va `height`
- `font-size`
- `background-color`
> Qatorda turib, o'lchami ham ishlashi uchun `inline-block` kerak.

? `display: none` va `visibility: hidden` farqi nimada?
- Farqi yo'q
+ `none` joyni ham olib tashlaydi, `hidden` joyni saqlaydi
- `hidden` joyni olib tashlaydi, `none` saqlaydi
- `none` faqat rasmlarda ishlaydi

? `position: absolute` element qayerga nisbatan joylashadi?
- Doim ekranning chap yuqori burchagiga
+ `position` berilgan eng yaqin ota-onaga nisbatan
- O'zining oldingi joyiga nisbatan
- Keyingi elementga nisbatan

? Sahifa aylantirilsa ham ekranda doim bir joyda turadigan element uchun nima yoziladi?
- `position: relative;`
- `position: static;`
+ `position: fixed;`
- `display: block;`

? `z-index` qaysi elementda ishlamaydi?
+ `position` berilmagan (static) elementda
- `position: absolute` elementda
- `position: relative` elementda
- `position: fixed` elementda
```

## Topshiriqlar

### 1. Gorizontal menyu · Oson

Ro'yxatdagi bandlarni bir qatorga tizing (`display`), markerlarini olib tashlang, havolalarni esa `inline-block` qilib, ichki bo'shliq va fon bering.

```html
<ul class="menyu">
  <li><a href="#">Bosh sahifa</a></li>
  <li><a href="#">Kurslar</a></li>
  <li><a href="#">Aloqa</a></li>
</ul>
```

```solution html
<style>
  .menyu {
    list-style: none;
    padding: 0;
  }
  .menyu li { display: inline; }
  .menyu a {
    display: inline-block;
    padding: 8px 14px;
    background-color: #0f766e;
    color: white;
    text-decoration: none;
    border-radius: 6px;
  }
</style>
<ul class="menyu">
  <li><a href="#">Bosh sahifa</a></li>
  <li><a href="#">Kurslar</a></li>
  <li><a href="#">Aloqa</a></li>
</ul>
```

### 2. Yashirin javob · Oson

Ikkita savol bor. Birinchi savolning javobini `display: none` bilan, ikkinchisinikini `visibility: hidden` bilan yashiring. Natijadagi farqni kuzating: qaysi biri joy egallab turibdi?

```html
<p>Eng katta sayyora qaysi?</p>
<p class="javob1">Yupiter</p>
<p>Eng yaqin yulduz qaysi?</p>
<p class="javob2">Quyosh</p>
<p>Savollar tugadi.</p>
```

```solution html
<style>
  .javob1 { display: none; }
  .javob2 { visibility: hidden; }
</style>
<p>Eng katta sayyora qaysi?</p>
<p class="javob1">Yupiter</p>
<p>Eng yaqin yulduz qaysi?</p>
<p class="javob2">Quyosh</p>
<p>Savollar tugadi.</p>
```

### 3. Chegirma belgisi · O'rtacha

Mahsulot kartochkasining o'ng yuqori burchagiga qizil «−20%» belgisini joylashtiring. Kartochka tayanch bo'lsin (`relative`), belgi esa `absolute`.

```html
<div class="mahsulot">
  <span class="chegirma">−20%</span>
  <h3>Sport oyoq kiyimi</h3>
  <p>400 000 so'm</p>
</div>
```

```solution html
<style>
  .mahsulot {
    position: relative;
    width: 220px;
    padding: 16px;
    border: 1px solid #e5e7eb;
    border-radius: 12px;
    font-family: Arial, sans-serif;
  }
  .chegirma {
    position: absolute;
    top: 10px;
    right: 10px;
    background-color: #dc2626;
    color: white;
    font-weight: bold;
    padding: 4px 8px;
    border-radius: 6px;
  }
</style>
<div class="mahsulot">
  <span class="chegirma">−20%</span>
  <h3>Sport oyoq kiyimi</h3>
  <p>400 000 so'm</p>
</div>
```

### 4. Yopishqoq sarlavha · O'rtacha

Balandligi 200px bo'lgan aylanadigan qutida (`overflow: auto`) sarlavha (`h3`) aylantirganda tepada yopishib tursin (`sticky`). Sarlavhaga fon bering, aks holda matn uning ostidan ko'rinib qoladi.

```html
<div class="maqola">
  <h3>Qoidalar</h3>
  <p>1. Darsga kechikmang.</p>
  <p>2. Uy vazifasini bajaring.</p>
  <p>3. Savol bersangiz, qo'l ko'taring.</p>
  <p>4. Telefonni ovozsiz qiling.</p>
  <p>5. Do'stlaringizga yordam bering.</p>
  <p>6. Sinfni toza tuting.</p>
  <p>7. Kitobingizni olib keling.</p>
</div>
```

```solution html
<style>
  .maqola {
    height: 200px;
    overflow: auto;
    border: 2px solid #cbd5e1;
    border-radius: 8px;
    font-family: Arial, sans-serif;
  }
  .maqola h3 {
    position: sticky;
    top: 0;
    margin: 0;
    padding: 8px 12px;
    background-color: #fef3c7;
  }
  .maqola p {
    margin: 0;
    padding: 6px 12px;
  }
</style>
<div class="maqola">
  <h3>Qoidalar</h3>
  <p>1. Darsga kechikmang.</p>
  <p>2. Uy vazifasini bajaring.</p>
  <p>3. Savol bersangiz, qo'l ko'taring.</p>
  <p>4. Telefonni ovozsiz qiling.</p>
  <p>5. Do'stlaringizga yordam bering.</p>
  <p>6. Sinfni toza tuting.</p>
  <p>7. Kitobingizni olib keling.</p>
</div>
```

### 5. Profil kartochkasi · Qiyin

Quyidagi profil kartochkasini yasang:

* kartochka — 260px kenglik, tayanch (`relative`), yuqori qismi 90px balandlikdagi rangli «muqova» (`.muqova`);
* avatar rasmi 80×80px, doira shaklida, oq chegara bilan, muqovaning pastki chegarasiga yarmi chiqib turadigan qilib `absolute` bilan markazga joylashtirilgan (maslahat: `left: 50%` va `margin-left: -40px`);
* avatar muqovaning **ustida** tursin (`z-index`);
* kartochkaning o'ng yuqori burchagida «Onlayn» yashil belgisi;
* ism va kasb matni avatar ostida, markazda (avatar uchun joy qoldiring: `padding-top`).

```html
<div class="profil">
  <div class="muqova"></div>
  <img class="avatar" src="/static/img/frontend/avatar.svg" alt="Avatar">
  <span class="onlayn">Onlayn</span>
  <div class="matn">
    <h3>Dilnoza Karimova</h3>
    <p>Frontend dasturchi</p>
  </div>
</div>
```

```solution html
<style>
  .profil {
    position: relative;
    width: 260px;
    border: 1px solid #e5e7eb;
    border-radius: 14px;
    overflow: hidden;
    font-family: Arial, sans-serif;
  }
  .muqova {
    height: 90px;
    background-color: #6366f1;
  }
  .avatar {
    position: absolute;
    top: 50px;
    left: 50%;
    margin-left: -40px;
    width: 80px;
    height: 80px;
    border-radius: 50%;
    border: 4px solid white;
    box-sizing: border-box;
    background-color: white;
    z-index: 2;
  }
  .onlayn {
    position: absolute;
    top: 10px;
    right: 10px;
    background-color: #22c55e;
    color: white;
    font-size: 12px;
    padding: 3px 8px;
    border-radius: 999px;
  }
  .matn {
    padding: 48px 16px 16px;
    text-align: center;
  }
  .matn h3 { margin: 0 0 4px; }
  .matn p {
    margin: 0;
    color: #6b7280;
  }
</style>
<div class="profil">
  <div class="muqova"></div>
  <img class="avatar" src="/static/img/frontend/avatar.svg" alt="Avatar">
  <span class="onlayn">Onlayn</span>
  <div class="matn">
    <h3>Dilnoza Karimova</h3>
    <p>Frontend dasturchi</p>
  </div>
</div>
```
