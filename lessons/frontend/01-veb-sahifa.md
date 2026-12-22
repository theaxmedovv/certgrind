---
title: Veb sahifa qanday ishlaydi
part: html-asoslari
summary: Frontend nima, HTML, CSS va JavaScript vazifasi, kerakli dasturlar, birinchi sahifa, teg, element va atribut
minutes: 20
---

Siz har kuni ochadigan har qanday sayt — yangiliklar, o'yinlar, maktab sayti — **veb sahifalardan** iborat. Saytning siz ko'radigan, bosadigan, o'qiydigan qismi **frontend** deyiladi. Uni yaratish uchun uchta til ishlatiladi, bu kursda esa ulardan ikkitasini — **HTML** va **CSS** ni — noldan o'rganamiz.

## Qoidalar

1. Veb sahifa — oddiy matnli fayl, uning kengaytmasi `.html` bo'ladi.
2. Saytning bosh sahifasi fayli odatda `index.html` deb nomlanadi.
3. Fayl va papka nomlarida faqat **kichik lotin harflari**, raqamlar va `-` belgisini ishlating: `mening-sahifam.html`. Bo'sh joy, katta harf va `'` belgisidan qoching.
4. HTML buyruqlari — **teglar** — burchakli qavs ichida yoziladi: `<p>`. Ko'p teglar juft bo'ladi: ochiluvchi `<p>` va yopiluvchi `</p>` (yopiluvchida `/` bor).
5. Teg nomlari kichik harflarda yoziladi: `<P>` emas, `<p>`.
6. Atribut faqat **ochiluvchi** tegda yoziladi: `nom="qiymat"`, qiymat qo'shtirnoq ichida.
7. Faylni o'zgartirgandan keyin uni saqlang (`Ctrl+S`) va brauzerda sahifani yangilang (`F5`) — o'zgarish shundagina ko'rinadi.

## Frontend nima?

Brauzerda manzil yozganingizda (masalan, `kun.uz`) brauzer internetdagi **serverga** so'rov yuboradi. Server javob sifatida fayllarni qaytaradi: HTML, CSS, rasmlar. Brauzer ularni o'qiydi va ekranga sahifa qilib «chizadi». Brauzerda ishlaydigan shu qism — frontend, serverdagi qism esa — backend.

Frontendning uch tili har xil ish bajaradi. Uni uy qurishga o'xshatish mumkin:

| Til | Vazifasi | Uyga o'xshatsak |
|---|---|---|
| HTML | Sahifa **mazmuni** va tuzilishi: sarlavha, matn, rasm, havola | Devorlar, xonalar, eshiklar |
| CSS | Sahifa **ko'rinishi**: rang, shrift, joylashuv, animatsiya | Bo'yoq, mebel, bezak |
| JavaScript | Sahifa **xulqi**: tugma bosilganda nimadir sodir bo'lishi | Elektr, chiroq, lift |

!!! info "Bu kursda"
    Avval HTML bilan sahifa mazmunini yaratishni (1–9-darslar), keyin CSS bilan uni chiroyli qilishni (10–19-darslar) o'rganasiz. Oxirgi darsda hammasini birlashtirib, o'zingiz haqingizda tayyor sahifa yasaysiz.

## Kerakli dasturlar

Veb sahifa yaratish uchun qimmat dastur kerak emas — ikkita bepul dastur yetarli:

* **Brauzer** — Google Chrome, Microsoft Edge yoki Firefox. Sahifani shu yerda ko'rasiz.
* **Kod muharriri** — [Visual Studio Code](https://code.visualstudio.com/) (VS Code). Unda kod yozasiz: u teglarni rangli ko'rsatadi va yozishni tezlashtiradi.
* VS Code uchun **Live Server** kengaytmasi (Extensions bo'limidan o'rnatiladi) — faylni saqlashingiz bilan brauzerdagi sahifa o'zi yangilanadi.

Bu sahifadagi misollarni esa hech narsa o'rnatmasdan sinab ko'rish mumkin: kodni o'zgartiring — natija pastdagi oynada darhol yangilanadi.

## Birinchi sahifa

Quyidagi kodda ikki qator bor. Birinchisi — sarlavha, ikkinchisi — oddiy matn (paragraf). Matnni o'zgartirib ko'ring: masalan, «dunyo» o'rniga ismingizni yozing.

```html
<h1>Salom, dunyo!</h1>
<p>Bu mening birinchi veb sahifam.</p>
```

Kod nima qiladi:

* `<h1>` … `</h1>` — ichidagi matnni **katta sarlavha** qiladi (h — heading, ya'ni sarlavha);
* `<p>` … `</p>` — ichidagi matnni **paragraf** (oddiy matn bo'lagi) qiladi (p — paragraph);
* brauzer teglarni ko'rsatmaydi — faqat ularning **natijasini**: katta qalin sarlavha va oddiy matn.

## Teg, element va atribut

HTML'ning uchta asosiy tushunchasini bitta havola misolida ko'raylik:

```htm
<a href="https://kun.uz">Yangiliklar</a>
```

| Qism | Nomi | Nima qiladi |
|---|---|---|
| `<a ...>` | ochiluvchi teg | «havola shu yerdan boshlanadi» |
| `href` | atribut nomi | tegga qo'shimcha ma'lumot: havola qayerga olib boradi |
| `"https://kun.uz"` | atribut qiymati | aniq manzil |
| `Yangiliklar` | mazmun | ekranda ko'rinadigan, bosiladigan matn |
| `</a>` | yopiluvchi teg | «havola shu yerda tugaydi» |

Ochiluvchi teg, mazmun va yopiluvchi teg birgalikda **element** deyiladi. Demak, yuqoridagi butun qator — bitta havola elementi.

```html
<h1>Mening sevimli saytlarim</h1>
<p>Yangiliklarni shu yerdan o'qiyman: <a href="https://kun.uz">kun.uz</a></p>
<p>Dasturlashni shu yerda o'rganaman: <a href="https://developer.mozilla.org">MDN</a></p>
```

Bu misolda havola paragraf **ichida** turibdi: elementlar bir-birining ichiga joylashishi mumkin. Havolani bosing — sayt yangi oynada ochiladi.

## Bo'sh elementlar

Ba'zi elementlarning mazmuni bo'lmaydi, shuning uchun ularda yopiluvchi teg ham yo'q. Ular **bo'sh** (void) elementlar deyiladi:

* `<br>` — matnni yangi qatorga o'tkazadi (break — uzish);
* `<hr>` — gorizontal chiziq tortadi (horizontal rule).

```html
<p>Toshkent<br>Samarqand<br>Buxoro</p>
<hr>
<p>Chiziqdan keyingi matn.</p>
```

## Brauzer xatolarni kechiradi, lekin…

Brauzer yopilmay qolgan tegni ko'pincha o'zi «tuzatishga» harakat qiladi, shuning uchun xato sezilmay qolishi mumkin. Quyidagi kodda `</h1>` unutilgan — natijada keyingi matn ham sarlavhaga aylanib ketdi:

```html
<!-- Bu kodda xato bor: </h1> yopilmagan -->
<h1>Bugungi dars
<p>Bu oddiy matn bo'lishi kerak edi.</p>
```

`Bugungi dars` so'zidan keyin `</h1>` yozing — matn joyiga tushadi. Shuning uchun qoida oddiy: **har bir ochilgan tegni yoping**.

!!! tip "Izoh yozish"
    `<!--` va `-->` orasidagi matn — **izoh** (komment). Brauzer uni ko'rsatmaydi: izoh kodni tushuntirish uchun yoziladi. Yuqoridagi misolning birinchi qatori — izoh.

## Sahifa kodini ko'rish

Istalgan saytning HTML kodini ko'rish mumkin:

* `Ctrl+U` — sahifaning to'liq kodi yangi oynada ochiladi;
* `F12` (yoki sichqonchaning o'ng tugmasi → **Tekshirish** / Inspect) — **dasturchi asboblari** (DevTools) ochiladi. Sahifadagi istalgan qismni bosib, uning qaysi teg ekanini ko'rasiz.

Bu — dasturchilarning eng sevimli asbobi. Kurs davomida undan ko'p foydalanamiz.

## Nima qilish kerak

O'z kompyuteringizda birinchi sahifani yarating:

1. VS Code va brauzerni o'rnating (agar hali yo'q bo'lsa). VS Code'da chap paneldagi **Extensions** bo'limidan **Live Server** kengaytmasini o'rnating.
2. Ish stolida `mening-saytim` nomli papka yarating.
3. VS Code'da **File → Open Folder** orqali shu papkani oching.
4. Yangi fayl yarating va uni `index.html` deb saqlang.
5. Faylga yuqoridagi «Birinchi sahifa» misolini yozing (nusxalamang — qo'lda yozsangiz, tezroq eslab qolasiz).
6. `Ctrl+S` bilan saqlang. Fayl ustida o'ng tugmani bosib, **Open with Live Server** ni tanlang — sahifa brauzerda ochiladi.
7. Matnni o'zgartiring va saqlang: Live Server sahifani o'zi yangilaydi.
8. Brauzerda `F12` ni bosib, sarlavhangiz qaysi teg ekanini DevTools'da toping.

## O'zingizni tekshiring

```quiz
? Sahifaning **mazmuni va tuzilishi** qaysi til bilan yoziladi?
+ HTML
- CSS
- JavaScript
- Python
> HTML — sahifa skeleti: sarlavha, matn, rasm, havola. CSS — ko'rinishi, JavaScript — xulqi.

? Saytning bosh sahifasi fayli odatda qanday nomlanadi?
- `bosh-sahifa.txt`
- `Main.HTML`
+ `index.html`
- `sayt.css`

? Qaysi biri **yopiluvchi** teg?
- `<p>`
+ `</p>`
- `<p/>`
- `<\p>`
> Yopiluvchi tegda teg nomidan oldin `/` (oddiy chiziq) yoziladi.

? `<a href="https://kun.uz">Yangiliklar</a>` dagi `href` nima?
- Teg nomi
+ Atribut nomi
- Atribut qiymati
- Ekranda ko'rinadigan matn

? Qaysi element **bo'sh** (yopiluvchi tegi yo'q)?
- `<p>`
- `<h1>`
- `<a>`
+ `<br>`
> `<br>` va `<hr>` — bo'sh elementlar: ularning mazmuni ham, yopiluvchi tegi ham yo'q.

? Brauzer quyidagi kodni qanday ko'rsatadi?
| <p>Salom <!-- dunyo --></p>
+ Faqat `Salom`
- `Salom dunyo`
- `Salom <!-- dunyo -->`
- Hech narsa ko'rsatmaydi
> `<!--` va `-->` orasidagi matn — izoh, u ekranda ko'rinmaydi.
```

## Topshiriqlar

Har bir topshiriqni avval o'zingiz bajaring: kodni shu yerdagi oynada yozing yoki o'z `index.html` faylingizda. Natija ko'ngildagidek bo'lgandan keyingina yechim bilan solishtiring.

### 1. O'zim haqimda · Oson

`<h1>` sarlavhasiga ismingizni, `<p>` paragrafiga o'zingiz haqingizda bitta gap yozing (masalan, nechanchi sinfda o'qishingiz).

```html
<h1>Ismingiz</h1>
<p>Bu yerga o'zingiz haqingizda yozing.</p>
```

```solution html
<h1>Aziza Karimova</h1>
<p>Men 7-sinfda o'qiyman va veb sahifalar yaratishni o'rganyapman.</p>
```

### 2. Sevimli sayt · Oson

Paragraf ichida sevimli saytingizga havola qo'ying. Havola matni sayt nomi bo'lsin.

```solution html
<p>Mening sevimli saytim: <a href="https://www.wikipedia.org">Vikipediya</a></p>
```

### 3. Xatolarni toping · O'rtacha

Quyidagi kodda **uchta** xato bor. Ularni toping va tuzating, so'ng har bir xato nima edi — o'zingizga tushuntiring.

```html
<!-- Bu kodda xato bor: uchta xatoni toping -->
<H1>Mening maktabim</h1>
<p>Maktabimiz sayti: <a href=https://maktab.uz>shu yerda</a>
<p>Biz yangi binoda o'qiymiz.</p>
```

```solution html
<!-- 1) teg nomi kichik harfda: <h1>
     2) atribut qiymati qo'shtirnoqda: href="https://maktab.uz"
     3) birinchi paragraf yopilmagan edi: </p> qo'shildi -->
<h1>Mening maktabim</h1>
<p>Maktabimiz sayti: <a href="https://maktab.uz">shu yerda</a></p>
<p>Biz yangi binoda o'qiymiz.</p>
```

### 4. Kun tartibi · O'rtacha

«Mening kunim» sarlavhali sahifa yarating: ertalab, kunduzi va kechqurun nima qilishingiz haqida uchta paragraf yozing. Paragraflar orasini `<hr>` chizig'i bilan ajrating.

```solution html
<h1>Mening kunim</h1>
<p>Ertalab soat 7 da turaman, badantarbiya qilaman va nonushta qilaman.</p>
<hr>
<p>Kunduzi maktabda o'qiyman, tushlikdan keyin uy vazifalarini bajaraman.</p>
<hr>
<p>Kechqurun kitob o'qiyman va dasturlashni o'rganaman.</p>
```

### 5. Sevimli saytlarim sahifasi · Qiyin

Butun bir kichik sahifa yasang:

* `<h1>` sarlavha: «Sevimli saytlarim»;
* sarlavhadan keyin qisqa kirish paragrafi;
* uchta paragraf: har birida bitta saytga havola va u sizga nima uchun yoqishi haqida bir gap;
* paragraflar orasida `<hr>`;
* oxirida bitta paragrafda `<br>` yordamida uch qatorga yozilgan ma'lumot: ismingiz, sinfingiz, maktabingiz;
* kodning eng boshida izoh: sahifa nima haqida ekani.

```solution html
<!-- Sevimli saytlarim: o'zim tez-tez kiradigan saytlar ro'yxati -->
<h1>Sevimli saytlarim</h1>
<p>Bu sahifada men har kuni foydalanadigan uchta sayt haqida yozdim.</p>
<hr>
<p><a href="https://www.wikipedia.org">Vikipediya</a> — istalgan savolga javob topsa bo'ladigan erkin ensiklopediya.</p>
<hr>
<p><a href="https://developer.mozilla.org">MDN</a> — HTML va CSS bo'yicha eng to'liq qo'llanma.</p>
<hr>
<p><a href="https://scratch.mit.edu">Scratch</a> — bu yerda o'yinlar yasab, dasturlashni boshlaganman.</p>
<hr>
<p>Aziza Karimova<br>7-A sinf<br>15-maktab</p>
```
