---
title: O'lchamlar va box model
part: asoslar
summary: width va height (auto, px, %); max-width va min-width, max-height va min-height; box model — kontent, padding, chegara, margin; to'liq o'lchamni hisoblash; box-sizing: content-box va border-box
minutes: 25
w3s: css_height_width css_height_width_min_max css_boxmodel css3_box-sizing
---

Har bir HTML element brauzer uchun to'rtburchak quti (box). Bu qutining o'lchami to'rt qatlamdan yig'iladi: ichida kontent, uning atrofida padding, keyin chegara, eng tashqarida margin. Bu tuzilma **box model** deyiladi.

## Qoidalar

1. `width` va `height` — element kontent qismining kengligi va balandligi. Standart qiymat `auto`: brauzer o'zi hisoblaydi.
2. Blok element `width: auto` da butun qatorni egallaydi; `height: auto` da balandlik ichidagi kontentga qarab o'sadi.
3. `%` ota-elementga nisbatan hisoblanadi: `width: 50%` — ota kengligining yarmi.
4. `max-width` — kenglik bundan oshmaydi, `min-width` — bundan kamaymaydi. `max-height` va `min-height` ham shunday.
5. Box model: **kontent → padding → chegara → margin** (ichkaridan tashqariga).
6. Standart `box-sizing: content-box` da to'liq kenglik = width + chap/o'ng padding + chap/o'ng chegara (+ margin).
7. `box-sizing: border-box` da `width` padding va chegarani ham o'z ichiga oladi — o'lchamni hisoblash ancha oson.

## width va height

```html
<style>
  .q { background: #bfdbfe; border: 1px solid #1e40af; margin-bottom: 8px; }
</style>
<div class="q">width: auto — butun qator</div>
<div class="q" style="width: 50%;">width: 50% — ota-elementning yarmi</div>
<div class="q" style="width: 200px; height: 80px;">width: 200px; height: 80px</div>
<div class="q" style="width: 140px; height: 40px;">height: 40px, lekin matn juda uzun bo'lsa nima bo'ladi? U qutidan toshib chiqadi.</div>
```

* `width` va `height` faqat kontent qismiga tegishli: padding, chegara va margin ularga kirmaydi;
* oxirgi blokda balandlik qat'iy 40px — matn sig'madi va pastga toshib chiqdi. Shuning uchun matnli bloklarga odatda `height` emas, `min-height` beriladi;
* `height` dagi `%` faqat ota-elementning balandligi aniq berilgan bo'lsa ishlaydi.

### max-width va min-width

```html
<style>
  .mw { max-width: 360px; background: #dcfce7; border: 1px solid #15803d; padding: 8px; margin-bottom: 8px; }
  .w { width: 360px; background: #fee2e2; border: 1px solid #b91c1c; padding: 8px; margin-bottom: 8px; }
  .mh { min-height: 90px; background: #fef9c3; border: 1px solid #a16207; padding: 8px; }
</style>
<div class="mw">max-width: 360px — keng oynada 360px, tor oynada torayadi</div>
<div class="w">width: 360px — tor oynada ham 360px qoladi va chetdan chiqib ketadi</div>
<div class="mh">min-height: 90px — kamida 90px, matn ko'paysa o'sadi</div>
```

Natija oynasining kengligini o'zgartirib ko'ring (telefonda ham ochib ko'ring): yashil blok torayadi, qizil esa yo'q. Shuning uchun moslashuvchan saytlarda `width` o'rniga `max-width` ishlatiladi.

## Box model

```html
<style>
  .box {
    width: 220px;
    padding: 20px;
    border: 10px solid #7c3aed;
    margin: 25px;
    background: #ede9fe;
  }
</style>
<div style="background: #fde68a; padding: 1px 0;">
  <div class="box">Kontent: 220px. Atrofida 20px padding, 10px chegara, 25px margin.</div>
</div>
```

* sariq — ota-element; sariq bilan binafsha chegara orasidagi joy — **margin** (shaffof);
* binafsha chiziq — **chegara**;
* chegara ichidagi och binafsha joy — **padding** va **kontent** (ikkalasi ham fon rangida).

To'liq kenglik hisobi:

| Qism | Hisob | Natija |
|---|---|---|
| Kontent | `width` | 220px |
| Padding | 20 + 20 | 40px |
| Chegara | 10 + 10 | 20px |
| **Ko'rinadigan kenglik** | 220 + 40 + 20 | **280px** |
| Margin | 25 + 25 | 50px |
| **Egallagan joy** | 280 + 50 | **330px** |

Balandlik ham xuddi shunday hisoblanadi: height + tepa/past padding + tepa/past chegara (+ margin).

## box-sizing

```html
<style>
  .s { width: 250px; padding: 20px; border: 6px solid #0369a1; background: #e0f2fe; margin-bottom: 10px; }
  .cb { box-sizing: content-box; }
  .bb { box-sizing: border-box; }
  .chizgich { width: 250px; height: 8px; background: #f43f5e; margin-bottom: 10px; }
</style>
<div class="chizgich"></div>
<div class="s cb">content-box: 250 + 40 + 12 = 302px</div>
<div class="s bb">border-box: aynan 250px</div>
```

* qizil chiziq — aniq 250px uzunlikdagi «chizg'ich»;
* `content-box` (standart) — blok chizg'ichdan uzun, chunki padding va chegara kenglikka qo'shildi;
* `border-box` — blok chizg'ich bilan teng: brauzer kontent kengligini o'zi kamaytirdi (250 − 40 − 12 = 198px).

Ko'p saytlar CSS'ni shu qoida bilan boshlaydi:

```css
* {
  box-sizing: border-box;
}
```

## Nima qilish kerak

1. CSS faylingiz boshiga `* { box-sizing: border-box; }` yozing.
2. Asosiy bloklarga `width` emas, `max-width` bering — tor ekranda sahifa sig'adi.
3. Matnli bloklarga `height` emas, `min-height` bering — matn toshib chiqmaydi.
4. Element kutilgan joyga sig'masa, uning to'liq kengligini box model jadvali bo'yicha qo'lda hisoblab ko'ring.
5. **F12** → Elements → Computed bo'limidagi box model chizmasida har qatlam o'lchamini tekshiring.

## O'zingizni tekshiring

```quiz
? Box model qatlamlari ichkaridan tashqariga qanday tartibda?
- margin, chegara, padding, kontent
+ kontent, padding, chegara, margin
- kontent, chegara, padding, margin
- padding, kontent, chegara, margin

? Standart `box-sizing` da `width: 300px; padding: 10px; border: 5px solid;` — ko'rinadigan kenglik?
- 300px
- 310px
- 315px
+ 330px

? `box-sizing: border-box; width: 300px; padding: 10px; border: 5px solid;` — ko'rinadigan kenglik?
+ 300px
- 315px
- 330px
- 270px

? Tor ekranda ham sig'adigan, keng ekranda 600px dan oshmaydigan blok uchun?
- `width: 600px;`
+ `max-width: 600px;`
- `min-width: 600px;`
- `height: 600px;`

? Matn ko'paysa o'sadigan, lekin kamida 100px balandlikdagi blok uchun?
- `height: 100px;`
- `max-height: 100px;`
+ `min-height: 100px;`
- `line-height: 100px;`

? Margin box model'ning qaysi qismi?
- Chegara ichida, fon rangida
+ Chegara tashqarisida, shaffof
- Kontent ichida
- Paddingning bir qismi
```

## Topshiriqlar

### 1. Uch o'lcham · Oson

Uchta blok yozing: kengligi 100px, 200px va 300px; balandligi 50px; fonlari har xil rangda.

```solution html
<style>
  .b { height: 50px; margin-bottom: 6px; }
</style>
<div class="b" style="width: 100px; background: #fca5a5;"></div>
<div class="b" style="width: 200px; background: #fcd34d;"></div>
<div class="b" style="width: 300px; background: #86efac;"></div>
```

### 2. Maqola bloki · Oson

Maqola uchun blok yozing: kengligi ko'pi bilan 500px, markazda, padding 16px, fon oq, chegara 1px kulrang. Sahifa foni `#f1f5f9`.

```solution html
<style>
  body { background: #f1f5f9; }
  article { max-width: 500px; margin: 0 auto; padding: 16px; background: white; border: 1px solid #cbd5e1; }
</style>
<article>
  <h2>Maqola sarlavhasi</h2>
  <p>Keng ekranda blok 500px dan oshmaydi, tor ekranda esa torayadi.</p>
</article>
```

### 3. O'lchamni hisoblash · O'rtacha

Blokning ko'rinadigan kengligi aniq 320px bo'lishi kerak. U 24px padding va 4px chegaraga ega. Standart `content-box` da `width` qancha bo'lishini hisoblab yozing va tekshirish uchun ostiga 320px lik qizil chiziq qo'ying.

```solution html
<style>
  .blok { width: 264px; padding: 24px; border: 4px solid #1d4ed8; background: #dbeafe; }
  .chiziq { width: 320px; height: 6px; background: red; margin-top: 6px; }
</style>
<!-- 320 - 2*24 - 2*4 = 264 -->
<div class="blok">Ko'rinadigan kengligi 320px</div>
<div class="chiziq"></div>
```

### 4. Bir xil kartalar · O'rtacha

Uchta karta yozing. Hammasi `width: 200px`, lekin paddinglari har xil: 8px, 20px va 36px. Kartalar kengligi baribir bir xil chiqishi uchun `box-sizing` ni to'g'ri qo'ying.

```solution html
<style>
  .karta { box-sizing: border-box; width: 200px; border: 2px solid #334155; background: #f8fafc; margin-bottom: 8px; }
</style>
<div class="karta" style="padding: 8px;">padding 8px</div>
<div class="karta" style="padding: 20px;">padding 20px</div>
<div class="karta" style="padding: 36px;">padding 36px</div>
```

### 5. Box model namunasi · Qiyin

Box model'ni ko'rsatadigan chizma yasang: eng tashqarida to'q sariq rangli «margin» qatlami, ichida qora «chegara», ichida yashil «padding», markazda ko'k «kontent» bloki. Har qatlamda uning nomi yozilgan bo'lsin. Qatlamlarni ichma-ich div lar bilan qiling, har birining paddingi 18px.

```solution html
<style>
  .qatlam { padding: 18px; text-align: center; font-family: Arial; font-size: 13px; }
  .margin { background: #fdba74; }
  .chegara { background: #1f2937; color: white; }
  .padding { background: #86efac; color: #14532d; }
  .kontent { background: #93c5fd; color: #1e3a8a; padding: 24px; }
</style>
<div class="qatlam margin">margin
  <div class="qatlam chegara">chegara
    <div class="qatlam padding">padding
      <div class="kontent">kontent</div>
    </div>
  </div>
</div>
```
