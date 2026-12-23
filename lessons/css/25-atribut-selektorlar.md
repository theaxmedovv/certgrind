---
title: Atribut selektorlari
part: komponentlar
summary: [atribut] — atributi bor elementlar; [atribut="qiymat"] — aniq qiymat; [atribut~="so'z"] — so'zlar ro'yxatida bor; [atribut|="qiymat"] — qiymat yoki qiymat- bilan boshlanadi; [atribut^=], [atribut$=], [atribut*=] — boshlanishi, oxiri, ichida; i belgisi bilan katta-kichik harfni farqlamaslik; formalar va havolalarda qo'llash
minutes: 20
w3s: css_attribute_selectors css_attribute_selectors_advanced
---

Atribut selektori elementni uning HTML atributi va atribut qiymati bo'yicha tanlaydi. Masalan, yangi oynada ochiladigan havolalarni (`target="_blank"`), PDF fayl havolalarini (`href` `.pdf` bilan tugaydi) yoki matn maydonlarini (`type="text"`) class qo'shmasdan alohida bezash mumkin.

## Qoidalar

1. `[atribut]` — shu atributi bor hamma elementlar: `a[target]`.
2. `[atribut="qiymat"]` — qiymati **aynan** shunday: `input[type="email"]`.
3. `[atribut~="so'z"]` — qiymat probel bilan ajratilgan so'zlar ro'yxati va ularning **biri** shu so'z: `[title~="gul"]` (`title="qizil gul"` ga mos).
4. `[atribut|="qiymat"]` — qiymat **aynan** shu yoki shu so'z va chiziqcha bilan boshlanadi: `[lang|="uz"]` → `uz`, `uz-Latn`.
5. `[atribut^="..."]` — shu bilan **boshlanadi**: `a[href^="https"]`.
6. `[atribut$="..."]` — shu bilan **tugaydi**: `a[href$=".pdf"]`.
7. `[atribut*="..."]` — qiymat ichida **istalgan joyda** bor: `a[href*="youtube"]`. Oxiriga ` i` qo'shilsa (`[href$=".pdf" i]`), katta-kichik harf farqlanmaydi.

## Atribut borligi va aniq qiymat

```html
<style>
  a[target] { background: #fef3c7; }
  a[target="_blank"]::after { content: " ↗"; }
  input[type="text"] { border: 2px solid #2563eb; }
  input[type="password"] { border: 2px solid #dc2626; }
  input[disabled] { background: #e2e8f0; }
  input { padding: 6px; margin: 4px 0; display: block; }
</style>
<p><a href="#">Oddiy havola</a> · <a href="https://www.w3schools.com" target="_blank">Yangi oynada</a></p>
<input type="text" placeholder="type=text — ko'k">
<input type="password" placeholder="type=password — qizil">
<input type="text" value="disabled atributi bor" disabled>
```

* `a[target]` — `target` atributi bor havola sariq fonli bo'ldi;
* `a[target="_blank"]::after` — yangi oynada ochiladigan havolaga strelka qo'shildi;
* `input[disabled]` — `disabled` qiymatsiz atribut, uning borligining o'zi yetarli.

## So'z va til bo'yicha

```html
<style>
  [title~="gul"] { border: 3px solid #db2777; }
  [lang|="uz"] { background: #dcfce7; }
  p { padding: 6px; }
</style>
<p title="qizil gul">title="qizil gul" — «gul» so'zi bor, tanlandi</p>
<p title="gullar bog'i">title="gullar bog'i" — «gullar» boshqa so'z, tanlanmadi</p>
<p lang="uz">lang="uz" — tanlandi</p>
<p lang="uz-Cyrl">lang="uz-Cyrl" — «uz-» bilan boshlanadi, tanlandi</p>
<p lang="ru">lang="ru" — tanlanmadi</p>
```

* `~=` butun so'zni qidiradi: «gullar» ichida «gul» bo'lsa ham, u alohida so'z emas;
* `|=` til kodlari uchun yaratilgan: `uz` yoki `uz-...`.

## Boshlanishi, oxiri va ichida

```html
<style>
  .h a { display: block; padding: 4px 0; }
  .h a[href^="https"] { color: #16a34a; }
  .h a[href^="http:"] { color: #dc2626; }
  .h a[href$=".pdf" i]::before { content: "📄 "; }
  .h a[href^="mailto:"]::before { content: "✉️ "; }
  .h a[href*="youtube"]::before { content: "▶️ "; }
</style>
<div class="h">
  <a href="https://maktab.example.uz">https — xavfsiz, yashil</a>
  <a href="http://eski-sayt.example.uz">http — xavfsiz emas, qizil</a>
  <a href="/fayllar/jadval.pdf">dars jadvali (PDF)</a>
  <a href="/fayllar/QOIDALAR.PDF">qoidalar (katta harfli .PDF ham tanlandi)</a>
  <a href="mailto:ustoz@example.uz">ustozga xat</a>
  <a href="https://www.youtube.com/watch?v=abc">video dars</a>
</div>
```

* `^=` — boshlanishi bo'yicha: `https` va `mailto:` havolalari;
* `$=` — oxiri bo'yicha: `.pdf` fayllar, ` i` tufayli `.PDF` ham;
* `*=` — istalgan joyida: manzilida «youtube» bor havolalar.

| Selektor | `class="tugma katta"` ga mosmi? |
|---|---|
| `[class="tugma"]` | yo'q — qiymat aynan «tugma» emas |
| `[class~="tugma"]` | ha — so'zlardan biri |
| `[class^="tug"]` | ha — «tug» bilan boshlanadi |
| `[class$="katta"]` | ha — «katta» bilan tugaydi |
| `[class*="ma ka"]` | ha — shu bo'lak ichida bor |

## Formalarni bezash

```html
<style>
  .forma input:not([type="checkbox"]) { width: 100%; box-sizing: border-box; padding: 8px; margin: 4px 0 10px; border: 1px solid #cbd5e1; border-radius: 6px; }
  .forma input[required] { border-left: 4px solid #f59e0b; }
  .forma input[type="submit"] { background: #2563eb; color: white; border: none; cursor: pointer; }
  .forma label { font: 14px Arial; }
</style>
<form class="forma" style="max-width: 280px;">
  <label for="i">Ism</label><input id="i" type="text" required>
  <label for="t">Telefon</label><input id="t" type="tel">
  <label><input type="checkbox"> Eslab qolish</label>
  <input type="submit" value="Yuborish">
</form>
```

* `input:not([type="checkbox"])` — checkbox'dan boshqa hamma maydonlar to'liq kenglikda;
* `[required]` — majburiy maydonlarning chap chegarasi to'q sariq;
* `input[type="submit"]` — yuborish tugmasi alohida ko'rinishda.

## Nima qilish kerak

1. Forma maydonlarini `input[type="..."]` bilan turlariga qarab bezang — har biriga class yozish shart emas.
2. Tashqi va yangi oynada ochiladigan havolalarni `a[target="_blank"]` bilan belgilang.
3. Fayl havolalariga `$=` bilan turiga mos belgi qo'ying (`.pdf`, `.docx`, `.zip`).
4. Atribut qiymatini doim qo'shtirnoqda yozing: `[type="text"]`.
5. `~=` va `*=` farqini eslang: biri butun so'zni, ikkinchisi istalgan bo'lakni qidiradi.

## O'zingizni tekshiring

```quiz
? `target` atributi bor hamma havolalarni tanlaydigan selektor?
- `a.target`
+ `a[target]`
- `a:target`
- `a#target`

? `href` qiymati `.pdf` bilan tugaydigan havolalar?
- `a[href^=".pdf"]`
+ `a[href$=".pdf"]`
- `a[href*=".pdf" start]`
- `a[href~=".pdf"]`

? `[title~="olma"]` qaysi elementga mos keladi?
+ `title="qizil olma"`
- `title="olmalar"`
- `title="olma-nok"`
- `title="nokolma"`

? `https` bilan boshlanadigan havolalar?
+ `a[href^="https"]`
- `a[href$="https"]`
- `a[href|="https"]`
- `a[https]`

? `[href$=".pdf" i]` dagi `i` nima qiladi?
- Faqat ichki havolalarni tanlaydi
+ Katta-kichik harfni farqlamaydi
- Kursiv qiladi
- Teskari tanlaydi
```

## Topshiriqlar

### 1. Yangi oyna havolalari · Oson

`target="_blank"` bo'lgan havolalar binafsha rangda va oxirida « ↗» belgisi bilan chiqsin. Oddiy havolalar o'zgarmasin.

```solution html
<style>
  a[target="_blank"] { color: #7c3aed; }
  a[target="_blank"]::after { content: " ↗"; }
</style>
<p><a href="#">Ichki sahifa</a></p>
<p><a href="https://developer.mozilla.org" target="_blank">MDN</a></p>
```

### 2. Maydon turlari · Oson

Uchta maydon yozing: `text`, `email`, `number`. `email` maydon foni och ko'k, `number` maydon kengligi 80px bo'lsin — faqat atribut selektorlari bilan.

```solution html
<style>
  input { display: block; margin: 6px 0; padding: 6px; }
  input[type="email"] { background: #e0f2fe; }
  input[type="number"] { width: 80px; }
</style>
<input type="text" placeholder="Ism">
<input type="email" placeholder="Email">
<input type="number" placeholder="Yosh">
```

### 3. Fayl belgilari · O'rtacha

Beshta fayl havolasi yozing: `.pdf`, `.docx`, `.zip`, `.PDF` (katta harfda) va `.png`. Har turiga `::before` bilan belgi qo'ying: PDF — 📄, DOCX — 📝, ZIP — 🗜️, PNG — 🖼️. Katta harfli PDF ham belgi olsin.

```solution html
<style>
  a { display: block; padding: 3px 0; }
  a[href$=".pdf" i]::before { content: "📄 "; }
  a[href$=".docx" i]::before { content: "📝 "; }
  a[href$=".zip" i]::before { content: "🗜️ "; }
  a[href$=".png" i]::before { content: "🖼️ "; }
</style>
<a href="jadval.pdf">Dars jadvali</a>
<a href="insho.docx">Insho</a>
<a href="loyiha.zip">Loyiha fayllari</a>
<a href="QOIDALAR.PDF">Qoidalar</a>
<a href="rasm.png">Rasm</a>
```

### 4. Til bo'yicha qo'shtirnoq · O'rtacha

Uchta iqtibos (`blockquote`) yozing: `lang="uz"`, `lang="ru"`, `lang="en"`. `[lang|="uz"]` va boshqalar uchun chap chegara rangini har xil qiling: o'zbekcha — yashil, ruscha — ko'k, inglizcha — qizil.

```solution html
<style>
  blockquote { margin: 8px 0; padding: 6px 12px; border-left: 5px solid; }
  [lang|="uz"] { border-color: #16a34a; }
  [lang|="ru"] { border-color: #2563eb; }
  [lang|="en"] { border-color: #dc2626; }
</style>
<blockquote lang="uz">Ilm — saodat kalitidir.</blockquote>
<blockquote lang="ru">Повторение — мать учения.</blockquote>
<blockquote lang="en">Practice makes perfect.</blockquote>
```

### 5. Havolalar xaritasi · Qiyin

Havolalar ro'yxatini quyidagicha bezang (har biri alohida qoida): `https` bilan boshlanadigan — yashil; `http:` bilan boshlanadigan — qizil va ostida to'lqinli chiziq; manzilida `youtube` bor — oldida «▶️ »; `mailto:` — oldida «✉️ »; `tel:` — oldida «📞 »; `#` bilan boshlanadigan (sahifa ichidagi) — kulrang va kursiv.

```solution html
<style>
  .xarita a { display: block; padding: 3px 0; }
  .xarita a[href^="https"] { color: #16a34a; }
  .xarita a[href^="http:"] { color: #dc2626; text-decoration: underline wavy; }
  .xarita a[href*="youtube"]::before { content: "▶️ "; }
  .xarita a[href^="mailto:"]::before { content: "✉️ "; }
  .xarita a[href^="tel:"]::before { content: "📞 "; }
  .xarita a[href^="#"] { color: #64748b; font-style: italic; }
</style>
<div class="xarita">
  <a href="https://maktab.example.uz">Maktab sayti</a>
  <a href="http://eski.example.uz">Eski sayt</a>
  <a href="https://www.youtube.com/watch?v=abc">Video dars</a>
  <a href="mailto:ustoz@example.uz">Ustozga xat</a>
  <a href="tel:+998901234567">Qo'ng'iroq qilish</a>
  <a href="#qoidalar">Qoidalar bo'limi</a>
</div>
```
