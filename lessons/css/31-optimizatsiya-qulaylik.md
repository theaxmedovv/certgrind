---
title: CSS optimizatsiya va qulaylik (accessibility)
part: qiymatlar
summary: Tez yuklanadigan CSS — tashqi fayl, kam fayl, qisqartirish (minify), ortiqcha qoidalardan tozalash, oddiy selektorlar, shriftlar va rasmlar; qulaylik — rang kontrasti, faqat rangga tayanmaslik, fokus ko'rinishi, matn o'lchami, prefers-reduced-motion, ko'rinmas yozuv (visually hidden), display: none va ekran o'quvchilar
minutes: 25
w3s: css_performance css_accessibility
---

Yaxshi CSS faqat chiroyli bo'lishi bilan cheklanmaydi. U **tez** yuklanishi kerak — sekin internetda ham sahifa darhol ko'rinsin. Va u **qulay** bo'lishi kerak — ko'zi zaif, rangni farqlay olmaydigan, sichqoncha o'rniga klaviatura ishlatadigan yoki ekran o'quvchi dastur bilan ishlaydigan odamlar ham saytdan bemalol foydalana olsin.

## Qoidalar

1. CSS'ni alohida `.css` faylga yozing va `<link>` bilan ulang — brauzer uni bir marta yuklab, keyingi sahifalarda keshdan oladi.
2. Fayllar sonini kamaytiring, ishlatilmayotgan qoidalarni o'chiring; saytga qo'yishdan oldin faylni qisqartiring (minify — probel va izohlarsiz).
3. Selektorlarni oddiy saqlang (`.menyu-havola`, `body div ul li a` emas); shrift va rasmlarni faqat kerakli o'lcham va qalinlikda yuklang.
4. Matn va fon orasidagi kontrast kamida **4.5:1** (katta matnda 3:1) bo'lishi kerak.
5. Ma'lumotni faqat rang bilan bermang: xato maydonini qizil qilish bilan birga matn yoki belgi ham qo'shing.
6. Fokus ko'rinishini olib tashlamang (`outline: none` dan keyin o'rniga boshqa aniq belgi bering); shrift o'lchamlarini `rem` bilan bering.
7. Harakatga sezgir foydalanuvchilar uchun `@media (prefers-reduced-motion: reduce)` ichida animatsiyalarni o'chiring yoki kamaytiring.

## Tez yuklanadigan CSS

```html
<!-- Yaxshi: bitta tashqi fayl, kesh ishlaydi -->
<link rel="stylesheet" href="/static/css/style.min.css">

<!-- Yomon: har sahifada katta <style> bloki va o'nlab alohida fayllar -->
```

```css
/* Qisqartirishdan oldin (o'qish uchun): */
.karta {
  padding: 16px;
  border: 1px solid #e2e8f0;
}

/* Qisqartirilgan (saytga qo'yish uchun): */
.karta{padding:16px;border:1px solid #e2e8f0}
```

```html
<style>
  /* Takrorlanuvchi qoidalar bitta class'ga yig'ildi */
  .tugma { padding: 8px 14px; border: none; border-radius: 6px; color: white; font: 15px Arial; }
  .yashil { background: #16a34a; }
  .kok { background: #2563eb; }
</style>
<button class="tugma yashil" type="button">Saqlash</button>
<button class="tugma kok" type="button">Yuborish</button>
```

* har tugma uchun to'liq qoida yozish o'rniga umumiy qismi `.tugma` ga, farqi kichik class'larga chiqarildi — fayl qisqardi va o'zgartirish oson bo'ldi;
* Google Fonts'dan faqat kerakli qalinliklarni ulang (`wght@400;700`), rasmlarni ko'rsatiladigan o'lchamiga yaqin qilib saqlang;
* «tezlik» testini brauzerda **F12** → Lighthouse bo'limida o'tkazish mumkin.

## Rang kontrasti

```html
<style>
  .k { padding: 10px; margin: 6px 0; font: 16px Arial; border-radius: 6px; }
</style>
<p class="k" style="background: #ffffff; color: #cbd5e1;">✗ Och kulrang matn oq fonda — kontrast 1.5:1, o'qib bo'lmaydi</p>
<p class="k" style="background: #ffffff; color: #94a3b8;">✗ Kulrang matn — 2.6:1, hali ham kam</p>
<p class="k" style="background: #ffffff; color: #475569;">✓ To'q kulrang matn — 7.6:1</p>
<p class="k" style="background: #facc15; color: #ffffff;">✗ Oq matn sariq fonda — 1.5:1</p>
<p class="k" style="background: #facc15; color: #422006;">✓ To'q jigarrang matn sariq fonda — taxminan 10:1</p>
```

* kontrastni **F12** → Elements → Styles dagi rang kvadratchasini bosib tekshirish mumkin: brauzer nisbatni va «AA/AAA» belgisini ko'rsatadi;
* «chiroyli och kulrang» matn ko'pchilik uchun o'qilmaydi — ayniqsa quyosh ostida telefonda.

## Faqat rangga tayanmaslik

```html
<style>
  .maydon { display: block; padding: 8px; margin: 4px 0 2px; border: 2px solid #cbd5e1; border-radius: 6px; width: 240px; }
  .xato-yomon { border-color: #dc2626; }
  .xato { border-color: #dc2626; border-width: 2px 2px 2px 6px; }
  .xabar { color: #b91c1c; font: 14px Arial; margin: 0 0 10px; }
  .xabar::before { content: "⚠ "; }
</style>
<label>Email (faqat rang)<input class="maydon xato-yomon" type="email" value="aziza@"></label>
<br>
<label>Email (rang + chiziq + matn)<input class="maydon xato" type="email" value="aziza@" aria-describedby="e-xato"></label>
<p class="xabar" id="e-xato">Email to'liq emas: @ belgisidan keyin domen yozing</p>
```

* birinchi maydonda xato faqat qizil chegara bilan ko'rsatilgan — qizil va yashilni farqlay olmaydigan odam (erkaklarning taxminan 8%) buni sezmaydi;
* ikkinchisida qalin chap chegara, belgi va aniq matn bor; `aria-describedby` ekran o'quvchiga xato matnini maydon bilan birga o'qitadi.

## Fokus, harakat va ko'rinmas yozuv

```html
<style>
  .t { padding: 8px 14px; margin: 4px; border: 2px solid #0f172a; background: white; border-radius: 6px; font: 15px Arial; }
  .t:focus-visible { outline: 3px solid #f59e0b; outline-offset: 2px; }
  .aylan { display: inline-block; width: 24px; height: 24px; border: 3px solid #cbd5e1; border-top-color: #2563eb;
           border-radius: 50%; animation: aylan 1s linear infinite; vertical-align: middle; }
  @keyframes aylan { to { transform: rotate(360deg); } }
  @media (prefers-reduced-motion: reduce) { .aylan { animation-duration: 4s; } }
  .korinmas { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
</style>
<button class="t" type="button">Tab bilan keling</button>
<button class="t" type="button" aria-label="Savatcha">🛒<span class="korinmas">Savatcha</span></button>
<p><span class="aylan"></span> Yuklanmoqda...</p>
```

* `:focus-visible` — fokus belgisi klaviatura bilan kelganda ko'rinadi, sichqoncha bilan bosganda esa ortiqcha ramka chiqmaydi;
* `prefers-reduced-motion` — tizim sozlamalarida «harakatni kamaytirish» yoqilgan bo'lsa, aylanish sekinlashadi (animatsiyalar 40-darsda);
* `.korinmas` — matn ekranda ko'rinmaydi, lekin ekran o'quvchi uni o'qiydi. `display: none` esa matnni ekran o'quvchidan ham yashiradi — farqni eslab qoling.

## Nima qilish kerak

1. Saytingizdagi hamma matn ranglarini F12 dagi kontrast tekshiruvidan o'tkazing.
2. Xato, muvaffaqiyat kabi holatlarni rang bilan birga matn yoki belgi bilan ko'rsating.
3. Sahifani faqat **Tab**, **Shift+Tab** va **Enter** bilan aylanib chiqing — hamma narsa yetib boriladimi va fokus ko'rinadimi.
4. Brauzerda shriftni 200% ga kattalashtiring — matn qirqilmasligi va bir-biriga chiqmasligi kerak.
5. CSS faylingizni ko'rib chiqing: takrorlanayotgan qoidalarni umumiy class'ga yig'ing, ishlatilmayotganlarini o'chiring.

## O'zingizni tekshiring

```quiz
? Oddiy matn uchun minimal tavsiya etilgan kontrast nisbati?
- 2:1
- 3:1
+ 4.5:1
- 10:1

? Nega CSS'ni alohida faylga yozish tezroq?
+ Brauzer faylni keshlaydi va keyingi sahifalarda qayta yuklamaydi
- Alohida fayl doim kichikroq
- `<style>` tegi ishlamaydi
- Fayl serverda bajariladi

? Forma maydonidagi xatoni ko'rsatishning eng qulay usuli?
- Faqat qizil chegara
- Faqat qizil fon
+ Rang bilan birga aniq matnli xabar
- Maydonni yashirish

? Matn ekranda ko'rinmasin, lekin ekran o'quvchi uni o'qisin. Nima ishlatiladi?
- `display: none;`
- `visibility: hidden;`
+ «visually hidden» uslubi (1px, overflow: hidden, clip-path)
- `opacity: 0;` va `height: 0;`

? `prefers-reduced-motion: reduce` nimani bildiradi?
- Foydalanuvchi qorong'i mavzuni tanlagan
+ Foydalanuvchi tizimda harakatni kamaytirishni so'ragan
- Internet sekin
- Ekran kichik
```

## Topshiriqlar

### 1. Kontrastni tuzatish · Oson

Quyidagi uchta blokning matn rangini kontrasti yetarli bo'ladigan qilib o'zgartiring: oq fonda `#d1d5db` matn, `#22c55e` yashil fonda oq matn, `#1e293b` to'q fonda `#475569` matn.

```solution html
<style>
  p { padding: 10px; font-family: Arial; }
</style>
<p style="background: #ffffff; color: #374151;">Oq fonda to'q kulrang matn</p>
<p style="background: #22c55e; color: #052e16;">Yashil fonda juda to'q yashil matn</p>
<p style="background: #1e293b; color: #e2e8f0;">To'q fonda och matn</p>
```

### 2. Umumiy class'ga yig'ish · Oson

Uchta ogohlantirish bloki uchun takrorlanayotgan qoidalarni (padding, burchak, shrift) bitta `.xabar` class'ga chiqaring, ranglarni esa `.ok`, `.ogoh`, `.xato` class'larida qoldiring.

```solution html
<style>
  .xabar { padding: 10px 14px; margin-bottom: 6px; border-radius: 8px; font: 15px Arial; }
  .ok { background: #dcfce7; color: #166534; }
  .ogoh { background: #fef9c3; color: #854d0e; }
  .xato { background: #fee2e2; color: #991b1b; }
</style>
<div class="xabar ok">Saqlandi</div>
<div class="xabar ogoh">Diqqat</div>
<div class="xabar xato">Xato</div>
```

### 3. Holatni belgi bilan ko'rsatish · O'rtacha

Uchta topshiriq holati ro'yxatini yozing: «Bajarildi», «Jarayonda», «Bajarilmadi». Har biri rang bilan birga `::before` dagi belgi (✓, …, ✗) va matn bilan ko'rsatilsin, rangni ko'rmaydigan odam ham farqni tushunsin.

```solution html
<style>
  ul { list-style: none; padding: 0; font-family: Arial; }
  li { padding: 6px 10px; margin-bottom: 4px; border-radius: 6px; }
  .bajarildi { background: #dcfce7; color: #166534; }
  .bajarildi::before { content: "✓ "; }
  .jarayonda { background: #fef9c3; color: #854d0e; }
  .jarayonda::before { content: "… "; }
  .bajarilmadi { background: #fee2e2; color: #991b1b; }
  .bajarilmadi::before { content: "✗ "; }
</style>
<ul>
  <li class="bajarildi">Matematika — Bajarildi</li>
  <li class="jarayonda">Fizika — Jarayonda</li>
  <li class="bajarilmadi">Kimyo — Bajarilmadi</li>
</ul>
```

### 4. Faqat ikonkali tugmalar · O'rtacha

Uchta faqat-emoji tugma yasang (🔍, ✏️, 🗑️). Har tugma ichida `.korinmas` class'li `span` da matnli nomi bo'lsin (ekranda ko'rinmaydi). Tugmalar fokusda `:focus-visible` bilan aniq outline olsin.

```solution html
<style>
  .korinmas { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
  .ik { font-size: 20px; padding: 6px 10px; margin: 2px; border: 1px solid #cbd5e1; border-radius: 6px; background: white; }
  .ik:focus-visible { outline: 3px solid #2563eb; outline-offset: 2px; }
</style>
<button class="ik" type="button">🔍<span class="korinmas">Qidirish</span></button>
<button class="ik" type="button">✏️<span class="korinmas">Tahrirlash</span></button>
<button class="ik" type="button">🗑️<span class="korinmas">O'chirish</span></button>
```

### 5. Harakatni hurmat qiladigan banner · Qiyin

Chapdan o'ngga siljib turadigan e'lon yozuvi bo'lgan banner yasang (`@keyframes`, `transform: translateX`). Tizimda harakatni kamaytirish yoqilgan bo'lsa (`prefers-reduced-motion: reduce`) animatsiya butunlay o'chsin va yozuv markazda tursin. Banner matni bilan fon orasidagi kontrast yuqori bo'lsin, banner ichidagi havola fokusda aniq ko'rinsin.

```solution html
<style>
  .banner { overflow: hidden; background: #1e3a8a; color: white; padding: 10px 0; font-family: Arial; }
  .banner p { margin: 0; white-space: nowrap; animation: suril 10s linear infinite; }
  .banner a { color: #fde047; }
  .banner a:focus-visible { outline: 3px solid #fde047; outline-offset: 2px; }
  @keyframes suril { from { transform: translateX(100%); } to { transform: translateX(-100%); } }
  @media (prefers-reduced-motion: reduce) {
    .banner p { animation: none; text-align: center; }
  }
</style>
<div class="banner">
  <p>Yangi CSS darslari qo'shildi! <a href="#">Ko'rish</a></p>
</div>
```
