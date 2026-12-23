---
title: Outline — chegaradan tashqaridagi chiziq
part: asoslar
summary: outline va border farqi; outline-style, outline-width, outline-color; outline qisqa yozuvi; outline-offset; fokus ko'rinishi va qulaylik
minutes: 15
w3s: css_outline css_outline_width css_outline_color css_outline_shorthand css_outline_offset
---

Outline — elementni chegaradan tashqarida o'rab turadigan chiziq. U chegaraga o'xshaydi, lekin ikkita muhim farqi bor: o'lchamga qo'shilmaydi (joy egallamaydi) va har tomonni alohida berib bo'lmaydi. Brauzerlar outline'ni klaviatura bilan tanlangan (fokusdagi) elementni ko'rsatish uchun ishlatadi.

## Qoidalar

1. Outline chegaradan **tashqarida** chiziladi va elementning o'lchamiga **qo'shilmaydi** — qo'shni elementlar surilmaydi.
2. `outline-style` majburiy: `solid`, `dashed`, `dotted`, `double`, `groove`, `ridge`, `inset`, `outset`, `none`.
3. `outline-width` — qalinlik (`thin`, `medium`, `thick` yoki `px`), `outline-color` — rang.
4. Qisqa yozuv: `outline: 3px dashed red;` — qalinlik, uslub, rang (har qanday tartibda, uslub shart).
5. Outline to'rt tomonga bir xil chiziladi: `outline-top` degan xususiyat **yo'q**.
6. `outline-offset` — outline bilan chegara orasidagi bo'sh joy; bu joy shaffof bo'ladi.
7. Fokus outline'ini `outline: none` bilan butunlay o'chirib qo'ymang — klaviatura bilan ishlaydiganlar qayerda turganini ko'rmay qoladi.

## Outline uslublari va qalinligi

```html
<style>
  p { padding: 6px; border: 1px solid #0f172a; margin: 18px 10px; outline-color: #dc2626; outline-width: 3px; }
</style>
<p style="outline-style: solid;">solid</p>
<p style="outline-style: dashed;">dashed</p>
<p style="outline-style: dotted;">dotted</p>
<p style="outline-style: double; outline-width: 6px;">double, 6px</p>
<p style="outline-style: groove; outline-width: 8px;">groove, 8px</p>
<p style="outline-style: ridge; outline-width: 8px;">ridge, 8px</p>
```

* ichkaridagi ingichka qora chiziq — chegara (`border`), tashqaridagi qizil — outline;
* `double`, `groove`, `ridge` farqi qalinroq outline'da yaxshi ko'rinadi.

## Outline joy egallamaydi

```html
<style>
  .b { display: inline-block; width: 90px; padding: 10px; background: #e0e7ff; text-align: center; }
  .chegara { border: 8px solid #f59e0b; }
  .outline { outline: 8px solid #f59e0b; }
</style>
<p><span class="b">A</span><span class="b chegara">border</span><span class="b">B</span></p>
<p><span class="b">A</span><span class="b outline">outline</span><span class="b">B</span></p>
```

* birinchi qatorda chegara qutini kattalashtirdi — «B» o'ngga surildi;
* ikkinchi qatorda outline hech narsani surmadi: u qo'shni bloklar ustiga chizildi.

## Qisqa yozuv va offset

```html
<style>
  .k { padding: 10px; margin: 22px 14px; border: 2px solid #0f766e; }
</style>
<div class="k" style="outline: dashed;">outline: dashed — faqat uslub</div>
<div class="k" style="outline: 4px dotted #7c3aed;">outline: 4px dotted #7c3aed</div>
<div class="k" style="outline: 3px solid #e11d48; outline-offset: 8px;">outline-offset: 8px — orada 8px shaffof joy</div>
<div class="k" style="outline: 2px solid #0284c7; outline-offset: -8px;">outline-offset: -8px — outline ichkariga kirdi</div>
```

* `outline: dashed;` — qalinlik `medium`, rang matn rangi bo'ldi;
* musbat offset outline'ni tashqariga suradi, manfiy — elementning ichiga.

## Fokus ko'rinishi

**Tab** tugmasini bosib, maydonlar va tugma orasida yuring:

```html
<style>
  input, button { font-size: 15px; padding: 6px 10px; margin: 6px 4px; border: 1px solid #94a3b8; border-radius: 6px; }
  input:focus, button:focus { outline: 3px solid #f59e0b; outline-offset: 2px; }
</style>
<input type="text" placeholder="Ism">
<input type="email" placeholder="Email">
<button type="button">Yuborish</button>
```

`:focus` — element tanlangan (fokusda) payt (psevdo-klasslar 20-darsda). Bu yerda brauzerning standart fokus chizig'i o'rniga yanada aniq to'q sariq outline berildi — fokusni olib tashlamay, uni chiroyliroq qilish to'g'ri yo'l.

## Nima qilish kerak

1. Elementni vaqtincha ajratib ko'rsatish kerak bo'lsa (masalan, sinab ko'rishda) `outline` ishlating — maket surilmaydi.
2. Fokus uslubini o'zgartirsangiz, `outline: none` o'rniga o'zingizning aniq outline'ingizni bering.
3. Outline elementga yopishib qolmasligi uchun `outline-offset: 2px` qo'shing.
4. Sahifadagi barcha forma maydonlari va tugmalarni **Tab** bilan aylanib, fokus aniq ko'rinishini tekshiring.

## O'zingizni tekshiring

```quiz
? Outline'ning chegaradan asosiy farqi nima?
- Outline faqat rangli bo'ladi
+ Outline o'lchamga qo'shilmaydi va qo'shni elementlarni surmaydi
- Outline faqat matnga beriladi
- Outline chegara ichida chiziladi

? Qaysi xususiyat mavjud emas?
- `outline-color`
- `outline-offset`
+ `outline-top`
- `outline-style`

? `outline-offset: 6px;` nima qiladi?
+ Outline bilan chegara orasida 6px bo'sh joy qoldiradi
- Outline qalinligini 6px qiladi
- Elementni 6px suradi
- Chegara qalinligini oshiradi

? Outline chiqishi uchun qaysi qism albatta kerak?
- Rang
- Qalinlik
+ Uslub
- Offset

? Fokus outline'i haqida qaysi gap to'g'ri?
- Uni har doim `outline: none` bilan o'chirish kerak
+ U klaviatura bilan ishlaydiganlarga qayerda turganini ko'rsatadi
- U faqat sichqonchada ishlaydi
- U elementni kattalashtiradi
```

## Topshiriqlar

### 1. Qizil outline · Oson

Paragrafga 1px qora chegara va 4px qizil yaxlit outline bering. Outline ko'rinishi uchun paragrafga 12px margin qo'ying.

```solution html
<style>
  p { border: 1px solid black; outline: 4px solid red; margin: 12px; padding: 6px; }
</style>
<p>Chegara va outline birga</p>
```

### 2. Offset bilan rasm · Oson

`/static/img/frontend/olma.svg` rasmini 120px kenglikda chiqaring: 3px ko'k outline, outline bilan rasm orasida 6px joy.

```solution html
<style>
  img { width: 120px; outline: 3px solid #2563eb; outline-offset: 6px; margin: 12px; }
</style>
<img src="/static/img/frontend/olma.svg" alt="Olma">
```

### 3. Surilmaydigan belgilash · O'rtacha

Bir qatorda to'rtta bir xil blok yozing (`display: inline-block`, kengligi 70px). Uchinchi blokni 5px qalin yashil chiziq bilan belgilang — lekin qolgan bloklar joyidan qimirlamasin.

```solution html
<style>
  .b { display: inline-block; width: 70px; padding: 10px 0; text-align: center; background: #e2e8f0; margin: 8px 4px; }
  .tanlangan { outline: 5px solid #16a34a; }
</style>
<span class="b">1</span><span class="b">2</span><span class="b tanlangan">3</span><span class="b">4</span>
```

### 4. Shtrix ramka · O'rtacha

Rasm yuklash maydoniga o'xshash blok yasang: fon `#f8fafc`, 2px shtrix kulrang outline, outline ichkarida — offset `-10px`, blok balandligi 120px, matn markazda.

```solution html
<style>
  .yuklash {
    height: 120px;
    background: #f8fafc;
    outline: 2px dashed #94a3b8;
    outline-offset: -10px;
    display: flex;
    align-items: center;
    justify-content: center;
    color: #475569;
  }
</style>
<div class="yuklash">Faylni shu yerga tashlang</div>
```

### 5. Chiroyli fokus · Qiyin

Kirish formasini yasang: login va parol maydonlari, «Kirish» tugmasi. Standart fokus chizig'i o'rniga: maydonlarda fokus paytida 3px ko'k (`#3b82f6`) outline, 2px offset va chegara rangi ham ko'k; tugmada fokusda 3px to'q sariq outline. Maydonlarning odatdagi chegarasi 1px kulrang, burchaklari 6px.

```solution html
<style>
  form { max-width: 260px; font-family: Arial; }
  label { display: block; margin-top: 10px; }
  input { width: 100%; box-sizing: border-box; padding: 8px; border: 1px solid #cbd5e1; border-radius: 6px; }
  input:focus { outline: 3px solid #3b82f6; outline-offset: 2px; border-color: #3b82f6; }
  button { margin-top: 14px; padding: 8px 18px; border: none; border-radius: 6px; background: #1e293b; color: white; }
  button:focus { outline: 3px solid #f59e0b; outline-offset: 2px; }
</style>
<form>
  <label for="login">Login</label>
  <input id="login" type="text">
  <label for="parol">Parol</label>
  <input id="parol" type="password">
  <button type="submit">Kirish</button>
</form>
```
