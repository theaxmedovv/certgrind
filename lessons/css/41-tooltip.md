---
title: Tooltip — maslahat oynachalari
part: advanced
summary: Tooltip nima; ichki span va position: absolute bilan tooltip; tepada, pastda, chapda, o'ngda joylashtirish; markazlash (left: 50% + translateX(-50%)); strelka — ::after va border uchburchagi; paydo bo'lish animatsiyasi (opacity, visibility, transition); data-* atributi va attr() bilan tooltip; title atributidan farqi va qulaylik
minutes: 25
w3s: css_tooltip css_tooltip_arrows
---

Tooltip — element ustiga sichqoncha kelganda yoki u fokus olganda chiqadigan kichik izoh oynachasi. Masalan, ikonka yonida «O'chirish», qisqartma ustida uning to'liq ma'nosi. HTML'ning `title` atributi ham shunday oyna chiqaradi, lekin uning ko'rinishini o'zgartirib bo'lmaydi va u kechikib chiqadi. CSS tooltip esa istalgan rang, shakl va joyda bo'ladi.

## Qoidalar

1. Asos: tashqi element `position: relative`, tooltip esa uning ichida `position: absolute` — tooltip tashqi elementga nisbatan joylashadi (15-dars).
2. Tooltip odatda yashirin turadi: `visibility: hidden; opacity: 0;`. Hover va fokusda `visibility: visible; opacity: 1;` bo'ladi.
3. Tepada joylashtirish: `bottom: 100%` (tashqi elementning tepasida); pastda — `top: 100%`; chapda — `right: 100%`; o'ngda — `left: 100%`.
4. Gorizontal markazlash: `left: 50%; transform: translateX(-50%);`. Vertikal markazlash: `top: 50%; transform: translateY(-50%);`.
5. Strelka — `::after` psevdo-elementi: `width` va `height` nol, faqat bitta tomoni rangli `border` — uchburchak hosil bo'ladi.
6. `display: none` o'rniga `visibility` + `opacity` ishlating — shunda `transition` bilan silliq paydo bo'ladi (`display` animatsiya qilinmaydi).
7. Tooltip faqat hover'da emas, `:focus-visible` (yoki `:focus-within`) da ham chiqsin — klaviatura foydalanuvchilari uchun.

## Oddiy tooltip

```html
<style>
  .tt { position: relative; display: inline-block; margin: 50px 20px 10px; border-bottom: 1px dotted #0f172a; font: 16px Arial; cursor: help; }
  .tt .matn { visibility: hidden; position: absolute; bottom: 100%; left: 50%; transform: translateX(-50%); margin-bottom: 8px;
              width: 140px; padding: 6px 8px; border-radius: 6px; background: #0f172a; color: white; font-size: 13px; text-align: center; }
  .tt:hover .matn, .tt:focus .matn { visibility: visible; }
</style>
<span class="tt" tabindex="0">HTML<span class="matn">HyperText Markup Language</span></span>
<span class="tt" tabindex="0">CSS<span class="matn">Cascading Style Sheets</span></span>
```

* `.tt` — `position: relative`, ichidagi `.matn` — `position: absolute`;
* `bottom: 100%` — tooltip pastki cheti `.tt` ning tepasida, `margin-bottom: 8px` — biroz oraliq;
* `left: 50%; transform: translateX(-50%)` — tooltip markazi so'zning markazida;
* `tabindex="0"` — `span` klaviatura bilan fokus oladi, shuning uchun `:focus` da ham tooltip chiqadi.

## To'rt tomonga

```html
<style>
  .g { display: flex; flex-wrap: wrap; gap: 20px; padding: 46px 110px; justify-content: center; font: 14px Arial; }
  .t { position: relative; padding: 8px 12px; border: 1px solid #94a3b8; border-radius: 6px; background: white; }
  .t span { visibility: hidden; position: absolute; white-space: nowrap; padding: 4px 8px; border-radius: 4px; background: #7c3aed; color: white; font-size: 12px; z-index: 1; }
  .t:hover span { visibility: visible; }
  .tepa span { bottom: calc(100% + 6px); left: 50%; transform: translateX(-50%); }
  .past span { top: calc(100% + 6px); left: 50%; transform: translateX(-50%); }
  .chap span { right: calc(100% + 6px); top: 50%; transform: translateY(-50%); }
  .ong span { left: calc(100% + 6px); top: 50%; transform: translateY(-50%); }
</style>
<div class="g">
  <div class="t tepa">Tepa<span>Men tepadaman</span></div>
  <div class="t past">Past<span>Men pastdaman</span></div>
  <div class="t chap">Chap<span>Men chapdaman</span></div>
  <div class="t ong">O'ng<span>Men o'ngdaman</span></div>
</div>
```

| Joy | Asosiy qoida | Markazlash |
|---|---|---|
| Tepa | `bottom: 100%` | `left: 50%; translateX(-50%)` |
| Past | `top: 100%` | `left: 50%; translateX(-50%)` |
| Chap | `right: 100%` | `top: 50%; translateY(-50%)` |
| O'ng | `left: 100%` | `top: 50%; translateY(-50%)` |

`calc(100% + 6px)` — element chetidan 6px uzoqroqda. `white-space: nowrap` — tooltip matni bir qatorda turadi.

## Strelka va silliq paydo bo'lish

```html
<style>
  .s { position: relative; display: inline-block; margin: 56px 30px 10px; padding: 8px 14px; border-radius: 6px; background: #2563eb; color: white; font: 14px Arial; border: none; }
  .s .ich { position: absolute; bottom: calc(100% + 10px); left: 50%; transform: translateX(-50%) translateY(6px);
            padding: 6px 10px; border-radius: 6px; background: #0f172a; color: white; font-size: 12px; white-space: nowrap;
            visibility: hidden; opacity: 0; transition: opacity 0.2s, transform 0.2s, visibility 0.2s; }
  .s .ich::after { content: ""; position: absolute; top: 100%; left: 50%; margin-left: -6px;
                   border-width: 6px; border-style: solid; border-color: #0f172a transparent transparent transparent; }
  .s:hover .ich, .s:focus-visible .ich { visibility: visible; opacity: 1; transform: translateX(-50%) translateY(0); }
</style>
<button class="s" type="button">Saqlash<span class="ich">Ctrl + S</span></button>
<button class="s" type="button">Chop etish<span class="ich">Ctrl + P</span></button>
```

Strelka qanday chiziladi:

* `::after` ning o'lchami 0×0, lekin 6px qalinlikdagi chegarasi bor. Nol o'lchamli elementning to'rt chegarasi to'rtta uchburchak bo'lib uchrashadi;
* faqat tepa chegara rangli (`#0f172a`), qolgan uchtasi `transparent` — pastga qaragan bitta uchburchak qoladi;
* `top: 100%` — strelka tooltipning pastida; `left: 50%; margin-left: -6px` — markazda (strelka kengligi 12px, yarmi 6px);
* paydo bo'lish: `opacity` va `transform` silliq o'zgaradi; `visibility` ham transition ro'yxatida — yashirinishda u oxirida o'zgaradi.

Strelka yo'nalishi: pastga — tepa chegara rangli, tepaga — pastki, o'ngga — chap, chapga — o'ng chegara rangli.

## data-* atributi bilan

```html
<style>
  [data-tip] { position: relative; display: inline-block; margin: 46px 10px 10px; padding: 6px 10px; border: 1px solid #cbd5e1; border-radius: 6px; font: 18px Arial; background: white; }
  [data-tip]::after { content: attr(data-tip); position: absolute; bottom: calc(100% + 6px); left: 50%; transform: translateX(-50%);
                      padding: 4px 8px; border-radius: 4px; background: #16a34a; color: white; font-size: 12px; white-space: nowrap;
                      opacity: 0; pointer-events: none; transition: opacity 0.2s; }
  [data-tip]:hover::after, [data-tip]:focus-visible::after { opacity: 1; }
</style>
<button type="button" data-tip="Qidirish" aria-label="Qidirish">🔍</button>
<button type="button" data-tip="Sozlamalar" aria-label="Sozlamalar">⚙️</button>
<button type="button" data-tip="Chiqish" aria-label="Chiqish">🚪</button>
```

* tooltip matni HTML'da `data-tip` atributida — qo'shimcha `span` kerak emas;
* `content: attr(data-tip)` — atribut qiymati `::after` ga matn bo'lib tushdi (21-dars);
* `pointer-events: none` — ko'rinmas tooltip sichqonchani «tutib qolmaydi»;
* ekran o'quvchi `::after` matnini har doim o'qimaydi, shuning uchun tugmaga `aria-label` ham berildi.

## Nima qilish kerak

1. Tooltip uchun ota-elementga `position: relative`, tooltipga `position: absolute` bering.
2. Tooltip hover bilan birga `:focus-visible` da ham chiqsin.
3. Silliq paydo bo'lish uchun `visibility` + `opacity` + `transition` ishlating.
4. Faqat ikonkadan iborat tugmalarga tooltip bilan birga `aria-label` ham yozing.
5. Tooltipga muhim ma'lumot yoki havola qo'ymang — telefonda hover yo'q, u ko'rinmay qolishi mumkin.

## O'zingizni tekshiring

```quiz
? Tooltip ota-elementga nisbatan joylashishi uchun ota-elementga nima beriladi?
- `position: absolute;`
+ `position: relative;`
- `display: flex;`
- `float: left;`

? Tooltip ota-elementning tepasida turishi uchun?
- `top: 100%;`
+ `bottom: 100%;`
- `left: 100%;`
- `margin-top: -100%;`

? Tooltip silliq paydo bo'lishi uchun nega `display: none` emas, `opacity` + `visibility` ishlatiladi?
- `display` ni CSS'da o'zgartirib bo'lmaydi
+ `display` animatsiya qilinmaydi, `opacity` esa silliq o'zgaradi
- `opacity` tezroq yuklanadi
- Farqi yo'q

? Pastga qaragan strelka uchun qaysi chegara rangli bo'ladi?
+ Tepa chegara (`border-top-color`)
- Pastki chegara
- Chap chegara
- Hammasi

? `content: attr(data-tip);` nima qiladi?
- `data-tip` nomli faylni yuklaydi
+ Elementning `data-tip` atributi qiymatini matn sifatida chiqaradi
- Tooltipni yashiradi
- Atributni o'chiradi
```

## Topshiriqlar

### 1. Pastki tooltip · Oson

«Bilimdon» so'zi ostida tooltip chiqsin: «Maktab test platformasi». `top: 100%`, markazda, to'q fon, oq matn, `visibility` bilan hover'da ko'rinadi.

```solution html
<style>
  .tt { position: relative; display: inline-block; margin-bottom: 50px; font: 18px Arial; border-bottom: 1px dotted; }
  .tt span { visibility: hidden; position: absolute; top: 100%; left: 50%; transform: translateX(-50%); margin-top: 6px; white-space: nowrap; padding: 5px 8px; border-radius: 5px; background: #1e293b; color: white; font-size: 13px; }
  .tt:hover span { visibility: visible; }
</style>
<span class="tt">Bilimdon<span>Maktab test platformasi</span></span>
```

### 2. Qisqartmalar · Oson

Matndagi uchta qisqartma (`<abbr>`: «AQSh», «BMT», «IT») uchun `data-tip` atributi va `::after` bilan tooltip yasang. Hover'da `opacity` bilan paydo bo'lsin.

```solution html
<style>
  p { margin-top: 40px; font: 16px Arial; line-height: 2; }
  abbr { position: relative; text-decoration: underline dotted; }
  abbr::after { content: attr(data-tip); position: absolute; bottom: 100%; left: 50%; transform: translateX(-50%); white-space: nowrap; padding: 3px 8px; border-radius: 4px; background: #0f172a; color: white; font-size: 12px; opacity: 0; pointer-events: none; transition: opacity 0.2s; }
  abbr:hover::after { opacity: 1; }
</style>
<p><abbr data-tip="Amerika Qo'shma Shtatlari">AQSh</abbr>, <abbr data-tip="Birlashgan Millatlar Tashkiloti">BMT</abbr> va <abbr data-tip="Axborot texnologiyalari">IT</abbr> haqida.</p>
```

### 3. Strelkali tooltip · O'rtacha

Tugma tepasida strelkali tooltip yasang: tooltip foni `#7c3aed`, strelka ham shu rangda, pastga qaragan (`::after`, 5px chegara). Hover va `:focus-visible` da ko'rinsin.

```solution html
<style>
  .t { position: relative; margin-top: 50px; padding: 8px 14px; border: 1px solid #7c3aed; border-radius: 6px; background: white; }
  .t span { visibility: hidden; position: absolute; bottom: calc(100% + 8px); left: 50%; transform: translateX(-50%); white-space: nowrap; padding: 5px 10px; border-radius: 6px; background: #7c3aed; color: white; font-size: 12px; }
  .t span::after { content: ""; position: absolute; top: 100%; left: 50%; margin-left: -5px; border: 5px solid transparent; border-top-color: #7c3aed; }
  .t:hover span, .t:focus-visible span { visibility: visible; }
</style>
<button class="t" type="button">Yordam<span>Savollar bo'limi</span></button>
```

### 4. O'ng tomondagi tooltip · O'rtacha

Forma maydoni yonidagi «?» belgisi uchun o'ng tomonda chiqadigan tooltip yasang: `left: calc(100% + 10px)`, vertikal markazda, chapga qaragan strelka (o'ng chegara rangli).

```solution html
<style>
  .yordam { position: relative; display: inline-block; width: 20px; height: 20px; border-radius: 50%; background: #64748b; color: white; text-align: center; font: bold 13px/20px Arial; cursor: help; }
  .yordam span { visibility: hidden; position: absolute; left: calc(100% + 10px); top: 50%; transform: translateY(-50%); white-space: nowrap; padding: 5px 9px; border-radius: 5px; background: #0f172a; color: white; font-weight: normal; }
  .yordam span::after { content: ""; position: absolute; right: 100%; top: 50%; margin-top: -5px; border: 5px solid transparent; border-right-color: #0f172a; }
  .yordam:hover span, .yordam:focus span { visibility: visible; }
</style>
<label>Parol <input type="password"></label>
<span class="yordam" tabindex="0">?<span>Kamida 8 ta belgi</span></span>
```

### 5. Silliq tooltipli ikonka paneli · Qiyin

To'rtta faqat-emoji tugmadan iborat vertikal panel yasang (chapda). Har tugmaning o'ng tomonida `data-tip` va `::after` bilan tooltip chiqsin, strelkasi `::before` da (chapga qaragan). Tooltip paydo bo'lganda chapdan 6px surilib kelsin (`translateX`), `opacity` 0.2s da o'zgarsin. Hover va `:focus-visible` da ishlasin, har tugmada `aria-label` bo'lsin.

```solution html
<style>
  .panel { display: inline-flex; flex-direction: column; gap: 6px; padding: 8px; background: #1e293b; border-radius: 10px; }
  .panel button { position: relative; width: 40px; height: 40px; border: none; border-radius: 8px; background: #334155; font-size: 18px; }
  .panel button::after, .panel button::before { position: absolute; top: 50%; opacity: 0; pointer-events: none; transition: opacity 0.2s, transform 0.2s; }
  .panel button::after { content: attr(data-tip); left: calc(100% + 12px); transform: translate(-6px, -50%); white-space: nowrap; padding: 5px 9px; border-radius: 5px; background: #f8fafc; color: #0f172a; font: 13px Arial; }
  .panel button::before { content: ""; left: calc(100% + 2px); transform: translate(-6px, -50%); border: 5px solid transparent; border-right-color: #f8fafc; }
  .panel button:hover::after, .panel button:focus-visible::after,
  .panel button:hover::before, .panel button:focus-visible::before { opacity: 1; transform: translate(0, -50%); }
</style>
<nav class="panel">
  <button type="button" data-tip="Bosh sahifa" aria-label="Bosh sahifa">🏠</button>
  <button type="button" data-tip="Darslar" aria-label="Darslar">📚</button>
  <button type="button" data-tip="Natijalar" aria-label="Natijalar">📊</button>
  <button type="button" data-tip="Sozlamalar" aria-label="Sozlamalar">⚙️</button>
</nav>
```
