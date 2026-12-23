---
title: Psevdo-klasslar — holat va joy bo'yicha tanlash
part: komponentlar
summary: Psevdo-klass yozilishi; interaktiv holatlar — :hover, :focus, :active, :visited, :checked, :disabled, :required, :valid, :invalid; tuzilma bo'yicha — :first-child, :last-child, :nth-child(n), :nth-of-type, :only-child, :not(), :empty; :lang
minutes: 30
w3s: css_pseudo_classes css_pseudo_classes_interactive css_pseudo_classes_structural
---

Psevdo-klass — elementni HTML'da yozilmagan, lekin brauzer biladigan **holati** bo'yicha tanlash usuli: sichqoncha ustidami, tanlanganmi, belgilanganmi, ro'yxatda nechanchi o'rinda turibdi. U ikki nuqta bilan yoziladi: `a:hover`, `li:first-child`. Psevdo-klasslar tufayli ko'p narsani JavaScript'siz qilish mumkin.

## Qoidalar

1. Yozilishi: `selektor:psevdo-klass { ... }` — orada probel **yo'q**: `a:hover`, `a :hover` emas.
2. Foydalanuvchi harakati: `:hover` (sichqoncha ustida), `:active` (bosilayotgan payt), `:focus` (tanlangan, masalan **Tab** bilan), `:visited` (ochilgan havola).
3. Forma holatlari: `:checked` (belgilangan checkbox/radio), `:disabled` va `:enabled`, `:required` va `:optional`, `:valid` va `:invalid` (qiymat to'g'ri yoki noto'g'ri), `:placeholder-shown`.
4. Tuzilma bo'yicha: `:first-child`, `:last-child`, `:only-child`, `:nth-child(n)`, `:nth-last-child(n)`.
5. `:nth-child()` ichida: aniq son (`3`), `odd` (toq), `even` (juft) yoki formula `an+b` (`3n` — har uchinchi, `n+4` — 4-dan boshlab).
6. `:first-of-type`, `:nth-of-type(n)` — faqat **bir xil turdagi** elementlar orasida sanaydi.
7. `:not(selektor)` — mos **kelmaydigan** elementlar; `:empty` — ichi butunlay bo'sh elementlar.

## Interaktiv holatlar

Sichqonchani olib keling, bosib turing, **Tab** bilan yuring:

```html
<style>
  .tugma { padding: 10px 18px; font-size: 15px; border: 2px solid #1d4ed8; background: white; color: #1d4ed8; border-radius: 8px; }
  .tugma:hover { background: #dbeafe; }
  .tugma:active { background: #1d4ed8; color: white; }
  .tugma:focus { outline: 3px solid #f59e0b; outline-offset: 2px; }
  .karta { padding: 12px; margin-top: 10px; background: #f1f5f9; border-radius: 8px; }
  .karta:hover p { color: #16a34a; }
</style>
<button class="tugma" type="button">Meni bosing</button>
<div class="karta">
  Karta ustiga kelsangiz, ichidagi paragraf yashil bo'ladi.
  <p>Men karta ichidagi paragrafman.</p>
</div>
```

* `:hover` — sichqoncha ustida och ko'k fon;
* `:active` — bosib turgan paytda to'q fon;
* `:focus` — **Tab** bilan kelinganda to'q sariq ramka;
* `.karta:hover p` — holat bitta elementda, o'zgarish esa uning ichidagi boshqa elementda: «karta ustida bo'lsa, ichidagi p».

### Forma holatlari

```html
<style>
  input { padding: 6px; margin: 4px 0; border: 2px solid #94a3b8; border-radius: 6px; }
  input:required { border-left-width: 6px; }
  input:invalid { border-color: #dc2626; }
  input:valid { border-color: #16a34a; }
  input:disabled { background: #e2e8f0; color: #94a3b8; }
  input:checked + label { color: #16a34a; font-weight: bold; }
</style>
<p><input type="email" required placeholder="Email (majburiy)"> — noto'g'ri bo'lsa qizil, to'g'ri bo'lsa yashil</p>
<p><input type="text" placeholder="Ism (ixtiyoriy)"></p>
<p><input type="text" value="O'zgartirib bo'lmaydi" disabled></p>
<p><input type="checkbox" id="rozi"><label for="rozi"> Shartlarga roziman</label></p>
```

* `:required` — majburiy maydonning chap chegarasi qalinroq;
* bo'sh majburiy email ham `:invalid` hisoblanadi; to'g'ri email yozilganda `:valid` bo'ladi;
* `:checked + label` — checkbox belgilansa, undan keyingi yozuv yashil va qalin bo'ladi (`+` kombinatori — 19-dars).

## Tuzilma bo'yicha tanlash

```html
<style>
  ol { width: 260px; }
  li:first-child { color: #dc2626; font-weight: bold; }
  li:last-child { color: #2563eb; font-weight: bold; }
  li:nth-child(even) { background: #f1f5f9; }
  li:nth-child(3n) { text-decoration: underline; }
</style>
<ol>
  <li>first-child — qizil</li>
  <li>juft — kulrang fon</li>
  <li>3n — tagiga chizilgan</li>
  <li>juft</li>
  <li>oddiy</li>
  <li>juft va 3n</li>
  <li>last-child — ko'k</li>
</ol>
```

| Yozuv | Tanlaydi |
|---|---|
| `:nth-child(2)` | faqat 2-element |
| `:nth-child(odd)` | 1, 3, 5, 7, ... |
| `:nth-child(even)` yoki `2n` | 2, 4, 6, ... |
| `:nth-child(3n)` | 3, 6, 9, ... |
| `:nth-child(n+4)` | 4-dan boshlab hammasi |
| `:nth-child(-n+3)` | birinchi uchtasi |
| `:nth-last-child(1)` | oxirgisi (`:last-child` bilan bir xil) |

### child va of-type farqi

```html
<style>
  .a p:first-child { background: #fecaca; }
  .b p:first-of-type { background: #bbf7d0; }
</style>
<div class="a">
  <h4>Sarlavha (birinchi bola)</h4>
  <p>p:first-child — bu p birinchi bola emas, tanlanmadi</p>
</div>
<div class="b">
  <h4>Sarlavha</h4>
  <p>p:first-of-type — birinchi p, tanlandi</p>
  <p>ikkinchi p</p>
</div>
```

* `p:first-child` — «birinchi bola, va u p bo'lsa». Birinchi bola `h4` bo'lgani uchun hech narsa tanlanmadi;
* `p:first-of-type` — «p lar orasida birinchisi», oldidagi `h4` hisobga olinmaydi.

### :not va :empty

```html
<style>
  .teglar span { display: inline-block; padding: 4px 10px; margin: 3px; border-radius: 999px; background: #e2e8f0; }
  .teglar span:not(.faol) { opacity: 0.5; }
  .katak { display: inline-block; width: 40px; height: 40px; margin: 3px; background: #c7d2fe; vertical-align: top; text-align: center; line-height: 40px; }
  .katak:empty { background: repeating-linear-gradient(45deg, #fee2e2, #fee2e2 5px, white 5px, white 10px); }
</style>
<div class="teglar"><span class="faol">HTML</span><span>CSS</span><span class="faol">Python</span><span>SQL</span></div>
<div><span class="katak">1</span><span class="katak"></span><span class="katak">3</span><span class="katak"></span></div>
```

* `span:not(.faol)` — `faol` class'i **yo'q** teglar xira bo'ldi;
* `:empty` — ichida hech narsa (hatto probel ham) bo'lmagan kataklar chiziqli fonga ega bo'ldi.

`:lang(uz)` — `lang="uz"` atributli elementlarni tanlaydi; ko'p tilli sahifalarda qo'shtirnoq kabi belgilarni tilga moslash uchun ishlatiladi.

## Nima qilish kerak

1. Har bir tugma va havolaga `:hover` va `:focus` uslubini yozing.
2. Jadval va ro'yxatlarda zebra uchun `:nth-child(even)` ishlating, class qo'shmang.
3. Formalarda `:invalid` va `:valid` bilan foydalanuvchiga darhol ishora bering.
4. Oxirgi elementdagi ortiqcha chiziq yoki masofani `:last-child` bilan olib tashlang.
5. Selektor kutilganidek ishlamasa, `:first-child` va `:first-of-type` farqini eslang.

## O'zingizni tekshiring

```quiz
? Sichqoncha element ustiga kelgandagi holat?
- `:focus`
+ `:hover`
- `:active`
- `:checked`

? `li:nth-child(odd)` qaysi elementlarni tanlaydi?
+ 1, 3, 5, ...
- 2, 4, 6, ...
- Faqat birinchisini
- Oxirgisini

? Belgilangan checkbox'ni tanlaydigan psevdo-klass?
- `:selected`
- `:active`
+ `:checked`
- `:valid`

? `li:nth-child(n+3)` nimani tanlaydi?
- Faqat 3-elementni
- Birinchi uchtasini
+ 3-elementdan boshlab hammasini
- Har uchinchisini

? `.menyu a:not(.faol)` nimani tanlaydi?
- Faqat `faol` class'li havolani
+ `faol` class'i bo'lmagan hamma havolalarni
- Menyudan tashqaridagi havolalarni
- Hech narsani

? Ota-elementda avval `h2`, keyin `p` lar bor. `p:first-child` nimani tanlaydi?
- Birinchi p ni
+ Hech narsani — birinchi bola h2
- Hamma p larni
- h2 ni
```

## Topshiriqlar

### 1. Hover kartalar · Oson

Uchta kartaning har biri sichqoncha ustiga kelganda chegarasi ko'k va fonni `#eff6ff` qilsin. Odatda chegarasi 1px kulrang.

```solution html
<style>
  .karta { display: inline-block; width: 120px; padding: 14px; margin: 4px; border: 1px solid #cbd5e1; border-radius: 8px; }
  .karta:hover { border-color: #2563eb; background: #eff6ff; }
</style>
<div class="karta">Python</div>
<div class="karta">HTML</div>
<div class="karta">CSS</div>
```

### 2. Birinchi va oxirgi · Oson

6 bandli ro'yxat yozing: birinchi band yashil, oxirgisi qizil, qolganlari oddiy.

```solution html
<style>
  li:first-child { color: green; }
  li:last-child { color: red; }
</style>
<ul>
  <li>1</li>
  <li>2</li>
  <li>3</li>
  <li>4</li>
  <li>5</li>
  <li>6</li>
</ul>
```

### 3. Forma tekshiruvi · O'rtacha

Uchta majburiy maydonli forma yozing: ism (`minlength="3"`), email, yosh (`type="number"`, `min="7"`, `max="18"`). Noto'g'ri qiymatli maydon chegarasi qizil, to'g'risi yashil bo'lsin, fokusdagi maydonda ko'k outline.

```solution html
<style>
  input { display: block; margin: 6px 0; padding: 6px; border: 2px solid #cbd5e1; border-radius: 6px; }
  input:invalid { border-color: #dc2626; }
  input:valid { border-color: #16a34a; }
  input:focus { outline: 3px solid #93c5fd; }
</style>
<form>
  <input type="text" minlength="3" required placeholder="Ism">
  <input type="email" required placeholder="Email">
  <input type="number" min="7" max="18" required placeholder="Yosh">
</form>
```

### 4. Har uchinchi va birinchi uchtasi · O'rtacha

9 ta kvadrat (`div`) yozing: birinchi uchtasi to'q sariq (`:nth-child(-n+3)`), har uchinchisi (`3n`) qalin chegarali, qolganlari kulrang.

```solution html
<style>
  .q { display: inline-block; width: 50px; height: 50px; margin: 3px; background: #e2e8f0; box-sizing: border-box; }
  .q:nth-child(-n+3) { background: #fdba74; }
  .q:nth-child(3n) { border: 4px solid #0f172a; }
</style>
<div>
  <div class="q"></div><div class="q"></div><div class="q"></div>
  <div class="q"></div><div class="q"></div><div class="q"></div>
  <div class="q"></div><div class="q"></div><div class="q"></div>
</div>
```

### 5. JavaScript'siz vazifalar ro'yxati · Qiyin

Vazifalar ro'yxatini yasang: har qatorda checkbox va uning `label` i. Checkbox belgilansa, yozuv kulrang va o'rtasidan chizilgan bo'lsin (`:checked + label`). Qatorlar zebra (`:nth-child(even)`), sichqoncha ustidagi qator ajralib tursin, oxirgi qatorda pastki chiziq bo'lmasin (`:last-child`).

```solution html
<style>
  .vazifalar { list-style: none; padding: 0; width: 300px; border: 1px solid #cbd5e1; border-radius: 8px; overflow: hidden; font-family: Arial; }
  .vazifalar li { padding: 8px 10px; border-bottom: 1px solid #e2e8f0; }
  .vazifalar li:nth-child(even) { background: #f8fafc; }
  .vazifalar li:hover { background: #eff6ff; }
  .vazifalar li:last-child { border-bottom: none; }
  .vazifalar input:checked + label { color: #94a3b8; text-decoration: line-through; }
</style>
<ul class="vazifalar">
  <li><input type="checkbox" id="v1"> <label for="v1">Matematika uy vazifasi</label></li>
  <li><input type="checkbox" id="v2"> <label for="v2">Kitob o'qish — 20 bet</label></li>
  <li><input type="checkbox" id="v3"> <label for="v3">CSS darsini tugatish</label></li>
  <li><input type="checkbox" id="v4"> <label for="v4">Xonani yig'ishtirish</label></li>
</ul>
```
