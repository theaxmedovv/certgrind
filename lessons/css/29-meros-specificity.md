---
title: Meros, specificity va !important — qaysi qoida yutadi
part: qiymatlar
summary: Meros qilinadigan va qilinmaydigan xususiyatlar; inherit, initial, unset; specificity — selektor og'irligi (inline, id, class/atribut/psevdo-klass, element/psevdo-element); hisoblash usuli; teng og'irlikda oxirgi qoida yutishi; !important va undan qachon qochish
minutes: 30
w3s: css_inheritance css_specificity css_specificity_hierarchy css_important
---

Bitta elementga bir nechta CSS qoidasi bir vaqtda tegishli bo'lishi mumkin: biri `p` ga, biri `.matn` ga, biri `#asosiy` ga yozilgan. Ular bir-biriga zid bo'lsa (masalan, uch xil rang), brauzer ulardan birini tanlashi kerak. Bu tanlov uchta qoidaga tayanadi: **meros**, **specificity** (selektor og'irligi) va **tartib**.

## Qoidalar

1. **Meros**: ba'zi xususiyatlar ota-elementdan bolalarga o'tadi — asosan matnga oidlari: `color`, `font-*`, `line-height`, `text-align`, `letter-spacing`, `visibility`, `list-style`.
2. O'lcham va joylashuvga oid xususiyatlar meros **qilinmaydi**: `width`, `margin`, `padding`, `border`, `background`, `display`, `position`.
3. Maxsus qiymatlar: `inherit` — ota-elementdan majburan olish; `initial` — CSS standart qiymati; `unset` — meros qilinadigan bo'lsa `inherit`, bo'lmasa `initial`.
4. **Specificity** — selektor og'irligi, to'rt daraja: inline `style` > `#id` > `.class`, `[atribut]`, `:psevdo-klass` > `element`, `::psevdo-element`. Universal `*` og'irligi nol.
5. Og'irlik daraja bo'yicha solishtiriladi: bitta id har qancha class'dan og'ir; bitta class har qancha element'dan og'ir.
6. Og'irlik teng bo'lsa, **keyin yozilgan** qoida yutadi.
7. `!important` hamma og'irlikni bosib o'tadi. Uni faqat juda zarur holatda ishlating — keyin o'zgartirish qiyinlashadi.

## Meros

```html
<style>
  .ota { color: #1d4ed8; font-family: Georgia, serif; border: 2px solid #1d4ed8; padding: 10px; }
  .ota p { border: inherit; }
  .ota .initial { color: initial; }
</style>
<div class="ota">
  Ota-element: ko'k, Georgia shrifti, ko'k chegara.
  <p>Bola: rangi va shriftini meros oldi. Chegarasini olmasdi — border: inherit bilan majburan oldi.</p>
  <span class="initial">color: initial — rang standart qiymatga (qora) qaytdi</span>
</div>
```

* `color` va `font-family` meros qilinadi — paragraf ham ko'k va Georgia shriftida;
* `border` meros qilinmaydi, shuning uchun `inherit` yozildi;
* `initial` — rangni CSS'ning standart qiymatiga qaytardi.

Meros tufayli `body` ga bitta `font-family` va `color` yozish butun sahifa uchun yetarli bo'ladi.

## Specificity — og'irlik

```html
<style>
  p { color: gray; }
  .matn { color: green; }
  #asosiy { color: red; }
  p.matn { font-weight: bold; }
</style>
<p>Faqat element selektori — kulrang</p>
<p class="matn">Element + class — yashil (class og'irroq)</p>
<p class="matn" id="asosiy">Element + class + id — qizil (id eng og'ir)</p>
<p class="matn" id="asosiy" style="color: purple;">Inline style — binafsha (hammasidan og'ir)</p>
```

Og'irlikni uch sonli hisob bilan solishtirish qulay — **(id, class, element)**:

| Selektor | Hisob | Izoh |
|---|---|---|
| `p` | (0, 0, 1) | bitta element |
| `.matn` | (0, 1, 0) | bitta class |
| `p.matn` | (0, 1, 1) | class + element |
| `#asosiy` | (1, 0, 0) | bitta id |
| `ul li a:hover` | (0, 1, 3) | psevdo-klass + 3 element |
| `#menyu .faol a` | (1, 1, 1) | id + class + element |
| `a[href^="https"]` | (0, 1, 1) | atribut class darajasida |
| `p::first-line` | (0, 0, 2) | psevdo-element element darajasida |
| `*` | (0, 0, 0) | og'irligi yo'q |

Sonlar chapdan solishtiriladi: (1, 0, 0) har doim (0, 15, 0) dan og'ir. Inline `style` bulardan ham ustun turadi.

### Teng og'irlikda tartib

```html
<style>
  .sariq { background: #fde68a; }
  .yashil { background: #bbf7d0; }
</style>
<p class="yashil sariq">class="yashil sariq" — fon yashil</p>
<p class="sariq yashil">class="sariq yashil" — baribir yashil</p>
```

* ikkala selektor bir xil og'irlikda (0, 1, 0);
* yutgan — CSS'da **keyin yozilgan** `.yashil`. HTML'dagi class'lar tartibi ahamiyatsiz.

## !important

```html
<style>
  #tugma { background: #2563eb; }
  .xavf { background: #dc2626 !important; }
  .tugma { color: white; padding: 8px 14px; border: none; border-radius: 6px; }
</style>
<button class="tugma xavf" id="tugma" type="button">.xavf !important — id'dan ham ustun</button>
```

* oddiy holatda `#tugma` (1, 0, 0) `.xavf` dan (0, 1, 0) og'irroq va fon ko'k bo'lardi;
* `!important` qo'shilgani uchun `.xavf` yutdi va fon qizil bo'ldi;
* `!important` ni boshqa `!important` qoidagina bosib o'ta oladi (unda yana specificity va tartib solishtiriladi). Har joyda `!important` yozila boshlasa, CSS boshqarib bo'lmaydigan holga keladi.

Qachon o'rinli: tashqi kutubxonaning inline uslubini bosib o'tish, yoki har doim ishlashi shart bo'lgan yordamchi class (`.yashirin { display: none !important; }`).

## Nima qilish kerak

1. Umumiy shrift va rangni `body` ga yozing — meros qolganini qiladi.
2. Uslublarni asosan class'lar bilan yozing; id va inline `style` dan qoching — ular og'ir, keyin o'zgartirish qiyin.
3. Qoida ishlamasa, **F12** → Styles da ustidan chizilgan xususiyatni toping: yonida qaysi selektor uni bosib o'tgani ko'rinadi.
4. Muammoni `!important` bilan emas, selektorni to'g'rilash yoki qoidani keyinroq yozish bilan hal qiling.
5. Selektor og'irligini (id, class, element) uch soni bilan hisoblashni mashq qiling.

## O'zingizni tekshiring

```quiz
? Qaysi xususiyat meros qilinadi?
- `border`
- `margin`
+ `color`
- `background-color`

? Qaysi selektor eng og'ir?
- `div p span`
- `.menyu .faol`
+ `#sarlavha`
- `ul li a:hover`

? `.a` va `.b` bir xil og'irlikda, `.b` CSS'da keyin yozilgan. `class="b a"` elementiga qaysi qoida ta'sir qiladi?
- `.a` — HTML'da oxirida
+ `.b` — CSS'da keyin yozilgan
- Ikkalasi ham ishlamaydi
- Tasodifiy

? `ul li a:hover` ning og'irligi (id, class, element)?
- (0, 0, 4)
+ (0, 1, 3)
- (1, 0, 3)
- (0, 2, 2)

? Ota-elementning chegarasini bolaga majburan berish uchun?
- `border: initial;`
+ `border: inherit;`
- `border: parent;`
- `border: !important;`

? `!important` haqida qaysi gap to'g'ri?
- Uni har bir qoidaga yozish yaxshi amaliyot
+ U specificity'ni bosib o'tadi, shuning uchun kam va o'ylab ishlatiladi
- U faqat id selektorlarida ishlaydi
- U meros qilishni o'chiradi
```

## Topshiriqlar

### 1. Butun sahifa shrifti · Oson

`body` ga shrift (Arial, sans-serif) va rang (`#334155`) bering. Ichida sarlavha, paragraf va ro'yxat yozing — hammasi meros bilan shu shrift va rangni olsin.

```solution html
<style>
  body { font-family: Arial, sans-serif; color: #334155; }
</style>
<h2>Sarlavha</h2>
<p>Paragraf ham shu shriftda.</p>
<ul><li>Ro'yxat ham</li><li>meros oldi</li></ul>
```

### 2. Og'irlikni sinash · Oson

Bitta paragrafga uchta qoida yozing: `p { color: gray; }`, `.izoh { color: green; }`, `#birinchi { color: orange; }`. Paragrafda ham class, ham id bo'lsin. Qaysi rang chiqishini oldindan aytib, keyin tekshiring.

```solution html
<style>
  p { color: gray; }
  .izoh { color: green; }
  #birinchi { color: orange; }
</style>
<!-- Javob: to'q sariq, chunki id eng og'ir -->
<p class="izoh" id="birinchi">Qaysi rangdaman?</p>
```

### 3. Havola rangini meros qilish · O'rtacha

Havolalar odatda ota-element rangini meros olmaydi (brauzer ularga o'z rangini beradi). `.karta` ichidagi havolalar karta matnining rangini olishi uchun `color: inherit` yozing; karta foni to'q, matn oq bo'lsin.

```solution html
<style>
  .karta { background: #1e293b; color: white; padding: 14px; border-radius: 8px; }
  .karta a { color: inherit; text-decoration: underline; }
</style>
<div class="karta">
  <p>Karta matni oq. <a href="#">Bu havola ham oq</a>, chunki rangini meros oldi.</p>
</div>
```

### 4. Tartibni tuzatish · O'rtacha

Tugma uslubi `.menyu .tugma { background: #2563eb; }` bilan yozilgan, hover esa `button:hover { background: #dc2626; }` bilan. Tugma hover'da qizarmayapti, chunki `button:hover` (0, 1, 1) `.menyu .tugma` dan (0, 2, 0) yengil. Hover qoidasining og'irligini oshirib (selektorni to'g'rilab, `!important` ishlatmasdan) muammoni tuzating.

```solution html
<style>
  .menyu .tugma { background: #2563eb; color: white; padding: 8px 14px; border: none; }
  /* button:hover (0, 1, 1) edi — yengil. Endi (0, 3, 0): */
  .menyu .tugma:hover { background: #dc2626; }
</style>
<div class="menyu">
  <button class="tugma" type="button">Ustimga keling</button>
</div>
```

### 5. Og'irliklar jadvali · Qiyin

Bitta `li` elementiga beshta qoida yozing (har biri boshqa fon rangi bilan): `li`, `ul li`, `.royxat li`, `.royxat .faol`, `#menyu .royxat li.faol`. HTML'da shu elementni yozing va yonidagi izohda har selektor og'irligini (id, class, element) ko'rinishida yozib, qaysi qoida yutishini belgilang.

```solution html
<style>
  li { background: #fee2e2; }                       /* (0, 0, 1) */
  ul li { background: #fef3c7; }                    /* (0, 0, 2) */
  .royxat li { background: #dcfce7; }               /* (0, 1, 1) */
  .royxat .faol { background: #dbeafe; }            /* (0, 2, 0) */
  #menyu .royxat li.faol { background: #ede9fe; }   /* (1, 2, 1) — yutadi */
  li { padding: 8px; }
</style>
<nav id="menyu">
  <ul class="royxat">
    <li class="faol">Fon binafsha: id bor qoida eng og'ir</li>
    <li>Oddiy band — yashil: .royxat li</li>
  </ul>
</nav>
```
