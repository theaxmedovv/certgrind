---
title: Kombinatorlar — selektorlarni bog'lash
part: komponentlar
summary: Avlod kombinatori (probel) — ichidagi hamma elementlar; bola kombinatori (>) — faqat bevosita bolalar; qo'shni aka-uka (+) — darhol keyingisi; umumiy aka-uka (~) — keyingi hammasi; kombinatorlarni birlashtirish
minutes: 20
w3s: css_combinators
---

Oddiy selektor (`p`, `.karta`, `#menyu`) elementni o'zining nomi yoki class'i bo'yicha tanlaydi. **Kombinator** esa ikki selektorni bog'lab, elementni boshqa elementga nisbatan **joyi** bo'yicha tanlaydi: «menyu ichidagi havolalar», «sarlavhadan keyingi birinchi paragraf» kabi. Bu HTML'ga ortiqcha class qo'shmasdan aniq elementlarni tanlash imkonini beradi.

## Qoidalar

1. **Avlod** kombinatori — probel: `div p` — `div` ichidagi **hamma** `p`, qanchalik chuqur joylashgan bo'lsa ham.
2. **Bola** kombinatori — `>`: `div > p` — faqat `div` ning **bevosita** bolasi bo'lgan `p` lar (nevaralar kirmaydi).
3. **Qo'shni aka-uka** kombinatori — `+`: `h2 + p` — `h2` dan **darhol keyin** kelgan bitta `p` (ikkalasining otasi bir xil).
4. **Umumiy aka-uka** kombinatori — `~`: `h2 ~ p` — `h2` dan keyin kelgan, bir otali **hamma** `p` lar.
5. Aka-uka kombinatorlari faqat **keyin** keladigan elementlarni tanlaydi — oldingilarini emas.
6. Kombinatorlarni zanjir qilish mumkin: `.menyu > li > a`.
7. Selektor o'ngdan chapga o'qiladi: `nav ul a` — «`a` lar, qaysiki `ul` ichida, qaysiki `nav` ichida».

## Avlod va bola

```html
<style>
  .avlod p { background: #fde68a; }
  .bola > p { outline: 2px solid #dc2626; }
</style>
<div class="avlod bola">
  <p>1 — div ning bevosita bolasi</p>
  <section>
    <p>2 — section ichida (div ning nevarasi)</p>
  </section>
  <p>3 — div ning bevosita bolasi</p>
</div>
```

* `.avlod p` (probel) — uchala paragraf ham sariq: ichida bo'lsa bo'ldi, chuqurligi muhim emas;
* `.bola > p` — qizil ramka faqat 1 va 3 da: 2-paragraf `section` ichida, u div ning bevosita bolasi emas.

## Qo'shni va umumiy aka-uka

```html
<style>
  h3 + p { color: #2563eb; font-weight: bold; }
  h3 ~ p { border-left: 4px solid #16a34a; padding-left: 8px; }
</style>
<div>
  <p>0 — h3 dan oldin (hech biri tanlamaydi)</p>
  <h3>Sarlavha</h3>
  <p>1 — darhol keyingisi: ko'k va qalin, yashil chiziqli</p>
  <p>2 — faqat yashil chiziq</p>
  <span>span — paragraf emas</span>
  <p>3 — oraga span tushgan bo'lsa ham, yashil chiziqli</p>
</div>
```

* `h3 + p` — faqat sarlavhadan darhol keyingi bitta paragraf ko'k bo'ldi;
* `h3 ~ p` — sarlavhadan keyingi hamma paragraflar, orada boshqa teg bo'lsa ham;
* 0-paragraf sarlavhadan **oldin** — aka-uka kombinatorlari orqaga qaramaydi.

## Amaliy misollar

```html
<style>
  .maqola h2 + p { font-size: 18px; color: #334155; }
  .menyu > li { display: inline-block; margin-right: 12px; }
  .menyu > li > a { color: #0f766e; text-decoration: none; font-weight: bold; }
  .menyu ul { font-size: 13px; }
  .forma input + label { margin-left: 4px; color: #475569; }
  .royxat li + li { border-top: 1px solid #e2e8f0; }
  .royxat { list-style: none; padding: 0; width: 220px; }
  .royxat li { padding: 6px 0; }
</style>
<div class="maqola">
  <h2>Kirish</h2>
  <p>Sarlavhadan keyingi birinchi paragraf — kattaroq «kirish» matni.</p>
  <p>Qolgan paragraflar oddiy.</p>
</div>
<ul class="menyu">
  <li><a href="#">Bosh sahifa</a></li>
  <li><a href="#">Kurslar</a>
    <ul><li><a href="#">ichki havola — qalin emas</a></li></ul>
  </li>
</ul>
<div class="forma"><input type="checkbox" id="e"><label for="e">Eslab qolish</label></div>
<ul class="royxat"><li>Birinchi</li><li>Ikkinchi</li><li>Uchinchi</li></ul>
```

* `h2 + p` — maqoladagi kirish paragrafiga class yozish shart bo'lmadi;
* `.menyu > li > a` — faqat birinchi darajadagi havolalar qalin, ichki menyudagilarga ta'sir qilmadi;
* `li + li` — «oldida aka-ukasi bor har bir li», ya'ni birinchidan tashqari hammasi. Shunday qilib chiziq faqat qatorlar **orasida** chiqdi.

## Nima qilish kerak

1. Ichki menyular bor joyda `>` bilan faqat kerakli darajani tanlang.
2. Elementlar orasidagi chiziq yoki masofa uchun `li + li` usulini ishlating — birinchi elementga alohida qoida kerak bo'lmaydi.
3. Selektorni juda uzun qilmang (`body div.asosiy section ul li a`) — 2–3 qism yetarli, aks holda keyin uni o'zgartirish qiyin.
4. **F12** konsolida `document.querySelectorAll("h2 + p")` deb yozib, selektor qaysi elementlarni tanlashini sinab ko'rish mumkin.

## O'zingizni tekshiring

```quiz
? `div p` qaysi paragraflarni tanlaydi?
- Faqat div dan keyingi paragraflarni
+ div ichidagi hamma paragraflarni, chuqurligidan qat'i nazar
- Faqat div ning bevosita bolalarini
- div bilan bir xil darajadagi paragraflarni

? `ul > li` qaysi elementlarni tanlaydi?
+ ul ning bevosita bolasi bo'lgan li larni
- ul ichidagi hamma li larni
- ul dan keyingi li ni
- li ichidagi ul larni

? `h2 + p` nechta paragrafni tanlaydi (har bir h2 uchun)?
+ Ko'pi bilan bitta — darhol keyingisini
- Keyingi hammasini
- h2 dan oldingisini
- Hech birini

? Sarlavhadan keyingi hamma paragraflarni tanlaydigan selektor?
- `h2 + p`
- `h2 > p`
+ `h2 ~ p`
- `h2 p`

? `li + li { border-top: 1px solid; }` natijasi?
- Hamma li ning tepasida chiziq
+ Birinchidan tashqari hamma li ning tepasida chiziq — qatorlar orasida
- Faqat oxirgi li da chiziq
- Faqat birinchi li da chiziq
```

## Topshiriqlar

### 1. Karta ichidagi sarlavhalar · Oson

`.karta` ichidagi hamma `h3` lar binafsha rangda bo'lsin. Kartadan tashqaridagi `h3` ga ta'sir qilmasin.

```solution html
<style>
  .karta h3 { color: #7c3aed; }
</style>
<h3>Tashqaridagi sarlavha — oddiy</h3>
<div class="karta">
  <h3>Karta sarlavhasi — binafsha</h3>
  <div><h3>Ichkaridagi sarlavha — u ham binafsha</h3></div>
</div>
```

### 2. Kirish paragrafi · Oson

Har bir `h2` dan darhol keyin keladigan paragraf kursiv va kulrang bo'lsin.

```solution html
<style>
  h2 + p { font-style: italic; color: #64748b; }
</style>
<h2>Bob 1</h2>
<p>Bu bob haqida qisqacha.</p>
<p>Oddiy matn.</p>
<h2>Bob 2</h2>
<p>Bu bob haqida qisqacha.</p>
```

### 3. Faqat birinchi daraja · O'rtacha

Ichma-ich ro'yxat yozing (tashqi `ul.menyu` ichida 3 ta `li`, ikkinchisining ichida yana `ul`). `>` bilan faqat tashqi `li` lar qalin va to'q ko'k bo'lsin, ichki ro'yxat bandlari oddiy qolsin.

```solution html
<style>
  .menyu > li { font-weight: bold; color: #1e3a8a; }
  .menyu ul li { font-weight: normal; color: #334155; }
</style>
<ul class="menyu">
  <li>Bosh sahifa</li>
  <li>Kurslar
    <ul>
      <li>Python</li>
      <li>HTML</li>
    </ul>
  </li>
  <li>Aloqa</li>
</ul>
```

### 4. Orasidagi chiziqlar · O'rtacha

Kengligi 260px markersiz ro'yxat yozing (5 band). Bandlar orasida 1px chiziq bo'lsin, lekin birinchi bandning tepasida va oxirgisining pastida chiziq bo'lmasin. Faqat `li + li` dan foydalaning.

```solution html
<style>
  ul { list-style: none; padding: 0; width: 260px; border: 1px solid #cbd5e1; }
  li { padding: 8px 10px; }
  li + li { border-top: 1px solid #cbd5e1; }
</style>
<ul>
  <li>Dushanba</li>
  <li>Seshanba</li>
  <li>Chorshanba</li>
  <li>Payshanba</li>
  <li>Juma</li>
</ul>
```

### 5. Ogohlantirishdan keyingilar · Qiyin

`.ogoh` class'li paragrafdan keyin keladigan hamma paragraflar xira bo'lsin (`opacity: 0.6`), darhol keyingisi esa qo'shimcha ravishda chapdan 4px to'q sariq chiziqli bo'lsin. Ogohlantirishdan oldingi paragraflar o'zgarmasin. Ogohlantirishning o'zi sariq fonda.

```solution html
<style>
  .ogoh { background: #fef3c7; padding: 8px; }
  .ogoh ~ p { opacity: 0.6; }
  .ogoh + p { border-left: 4px solid #f97316; padding-left: 8px; }
</style>
<p>1-qadam: faylni oching.</p>
<p>2-qadam: matnni yozing.</p>
<p class="ogoh">Diqqat: keyingi qadamlar hali tayyor emas.</p>
<p>3-qadam: saqlang.</p>
<p>4-qadam: yuboring.</p>
```
