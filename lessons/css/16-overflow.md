---
title: Overflow — sig'magan kontent bilan ishlash
part: joylashuv
summary: overflow qiymatlari — visible, hidden, scroll, auto; overflow-x va overflow-y alohida; uzun matnni uch nuqta bilan qisqartirish (text-overflow: ellipsis); overflow-wrap
minutes: 15
w3s: css_overflow css_overflow_xy
---

Agar elementning o'lchami berilgan bo'lsa-yu, ichidagi kontent unga sig'masa, kontent tashqariga «toshib chiqadi». `overflow` xususiyati bu holatda nima qilishni aytadi: toshib chiqqanini ko'rsatishmi, kesib tashlashmi yoki aylantirish (scroll) qo'shishmi.

## Qoidalar

1. `overflow` faqat o'lchami (`height`, `max-height` yoki `width`) cheklangan blok elementlarda ma'noga ega.
2. `visible` (standart) — kontent blokdan tashqariga chiqib, boshqa elementlar ustiga tushadi.
3. `hidden` — sig'magan qism kesib tashlanadi va ko'rinmaydi.
4. `scroll` — aylantirish chiziqlari **doim** chiqadi, kontent sig'sa ham.
5. `auto` — aylantirish faqat kerak bo'lganda chiqadi. Odatda aynan shu tanlanadi.
6. `overflow-x` — faqat gorizontal, `overflow-y` — faqat vertikal yo'nalishni boshqaradi.
7. Bir qatorli matnni uch nuqta bilan qisqartirish uchun uchta xususiyat birga kerak: `white-space: nowrap; overflow: hidden; text-overflow: ellipsis;`.

## overflow qiymatlari

```html
<style>
  .q { width: 210px; height: 80px; margin: 6px 6px 40px; padding: 6px; background: #e0f2fe; border: 2px solid #0369a1;
       display: inline-block; vertical-align: top; font-size: 14px; }
</style>
<div class="q" style="overflow: visible;"><b>visible</b> — bu matn qutiga sig'maydi, shuning uchun pastga toshib chiqadi va keyingi narsalar ustiga tushadi.</div>
<div class="q" style="overflow: hidden;"><b>hidden</b> — bu matn qutiga sig'maydi va ortiqcha qismi kesib tashlanadi, uni o'qib bo'lmaydi.</div>
<div class="q" style="overflow: scroll;"><b>scroll</b> — aylantirish chiziqlari doim bor. Bu matn qutiga sig'maydi, uni aylantirib o'qish mumkin.</div>
<div class="q" style="overflow: auto;"><b>auto</b> — aylantirish faqat kerak bo'lsa chiqadi. Bu matn qutiga sig'maydi, uni aylantirib o'qish mumkin.</div>
```

* `visible` da matn ko'k qutidan pastga chiqdi;
* `hidden` da kesildi — matnning bir qismi yo'qoldi. Muhim matnni bunday yashirish yaxshi emas;
* `scroll` va `auto` farqi: kontent sig'ganda `scroll` da bo'sh aylantirish chiziqlari qoladi, `auto` da qolmaydi.

## overflow-x va overflow-y

```html
<style>
  .x { width: 260px; overflow-x: auto; overflow-y: hidden; white-space: nowrap; border: 1px solid #94a3b8; padding: 8px; }
  .x span { display: inline-block; width: 90px; padding: 20px 0; margin-right: 6px; text-align: center; background: #fcd34d; }
  .y { height: 100px; overflow-y: auto; border: 1px solid #94a3b8; padding: 0 8px; margin-top: 10px; }
</style>
<div class="x"><span>1</span><span>2</span><span>3</span><span>4</span><span>5</span><span>6</span></div>
<div class="y">
  <p>overflow-y: auto — faqat vertikal aylantirish.</p>
  <p>Chat oynasi yoki uzun ro'yxat uchun qulay.</p>
  <p>Ichini pastga suring.</p>
  <p>Oxirgi qator.</p>
</div>
```

* birinchi blok — yonga aylantiriladigan galereya: elementlar bir qatorda (`white-space: nowrap`), sig'magani yon tomonga aylantiriladi;
* ikkinchi blok — balandligi cheklangan va faqat vertikal aylantiriladigan quti.

## Uzun matnni qisqartirish

```html
<style>
  .qator { width: 240px; border: 1px solid #cbd5e1; padding: 6px; margin-bottom: 6px; font-family: Arial; }
  .qisqa { white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  .bolin { overflow-wrap: break-word; }
</style>
<div class="qator qisqa">Fayl: matematika_uy_vazifasi_7-sinf_noyabr_oyi_yakuniy.pdf</div>
<div class="qator">Uzun so'z: Juda_uzun_bo'lingan_so'zsiz_yozilgan_matn_qatori_chetdan_chiqadi</div>
<div class="qator bolin">overflow-wrap: break-word — Juda_uzun_bo'lingan_so'zsiz_yozilgan_matn_qatori_endi_bo'linadi</div>
```

* birinchi qatorda nom sig'madi — oxiri «…» bilan almashtirildi;
* ikkinchisida probelsiz uzun so'z blokdan chiqib ketdi;
* `overflow-wrap: break-word` uzun so'zni kerakli joyida bo'lib, keyingi qatorga o'tkazdi.

## Nima qilish kerak

1. Balandligi cheklangan bloklarda `overflow: hidden` emas, `overflow: auto` ishlating — kontent yo'qolmaydi.
2. Uzun fayl nomlari va sarlavhalarni uch xususiyatli `ellipsis` qoidasi bilan qisqartiring.
3. Foydalanuvchi yozgan matnlarga (izohlar, xabarlar) `overflow-wrap: break-word` bering.
4. Sahifa yon tomonga aylanib qolsa, **F12** da chetdan chiqib turgan elementni toping va uning kengligini tuzating.

## O'zingizni tekshiring

```quiz
? `overflow` ning standart qiymati?
+ visible
- hidden
- auto
- scroll

? Aylantirish faqat kerak bo'lganda chiqishi uchun?
- `overflow: scroll;`
+ `overflow: auto;`
- `overflow: visible;`
- `overflow: hidden;`

? Faqat gorizontal aylantirishni boshqaradigan xususiyat?
+ `overflow-x`
- `overflow-y`
- `scroll-x`
- `overflow-horizontal`

? Bir qatorli matn oxirida «…» chiqishi uchun qaysi uchlik kerak?
- `overflow: auto; white-space: normal; text-overflow: dots;`
+ `white-space: nowrap; overflow: hidden; text-overflow: ellipsis;`
- `overflow: scroll; text-overflow: ellipsis;`
- `text-overflow: ellipsis;` ning o'zi yetarli

? `overflow: hidden` ning xavfi nima?
- Sahifa sekinlashadi
+ Sig'magan muhim kontent butunlay ko'rinmay qoladi
- Element kengayib ketadi
- Aylantirish chiziqlari doim chiqadi
```

## Topshiriqlar

### 1. Aylantiriladigan quti · Oson

Balandligi 120px, kengligi 260px blok yozing va ichiga 5 ta paragraf joylang. Vertikal aylantirish faqat kerak bo'lganda chiqsin.

```solution html
<style>
  .quti { width: 260px; height: 120px; overflow: auto; border: 1px solid #64748b; padding: 0 8px; }
</style>
<div class="quti">
  <p>1-paragraf</p>
  <p>2-paragraf</p>
  <p>3-paragraf</p>
  <p>4-paragraf</p>
  <p>5-paragraf</p>
</div>
```

### 2. Qisqartirilgan sarlavhalar · Oson

Kengligi 220px bo'lgan uchta sarlavha qatori yozing — uzun sarlavhalar bitta qatorda qolib, oxiri «…» bilan qisqartirilsin.

```solution html
<style>
  .sarlavha { width: 220px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; font-weight: bold; margin-bottom: 6px; }
</style>
<div class="sarlavha">Maktabimizda yangi kompyuter sinfi ochildi</div>
<div class="sarlavha">Olimpiadada g'olib bo'lgan o'quvchilar taqdirlandi</div>
<div class="sarlavha">Qisqa sarlavha</div>
```

### 3. Yonga aylanadigan kartalar · O'rtacha

Kengligi 300px konteynerda 8 ta 100px li kartani bir qatorda joylashtiring. Kartalar sig'magani uchun konteyner faqat gorizontal aylantirilsin, vertikal aylantirish bo'lmasin.

```solution html
<style>
  .lenta { width: 300px; overflow-x: auto; overflow-y: hidden; white-space: nowrap; padding: 8px; border: 1px solid #cbd5e1; }
  .lenta div { display: inline-block; width: 100px; height: 70px; margin-right: 8px; background: #a7f3d0; border-radius: 8px; }
</style>
<div class="lenta">
  <div></div><div></div><div></div><div></div><div></div><div></div><div></div><div></div>
</div>
```

### 4. Chat oynasi · O'rtacha

Chat oynasi yasang: kengligi 280px, balandligi 200px, ichidagi xabarlar vertikal aylantiriladi. Har xabar alohida blokda (fon, padding, 8px yumaloq), uzun so'zlar bo'linsin (`overflow-wrap: break-word`). Kamida 6 ta xabar yozing.

```solution html
<style>
  .chat { width: 280px; height: 200px; overflow-y: auto; border: 1px solid #94a3b8; border-radius: 10px; padding: 8px; background: #f8fafc; box-sizing: border-box; }
  .xabar { background: #dbeafe; padding: 6px 10px; border-radius: 8px; margin-bottom: 6px; overflow-wrap: break-word; }
</style>
<div class="chat">
  <div class="xabar">Salom!</div>
  <div class="xabar">Uy vazifasi qaysi sahifadan edi?</div>
  <div class="xabar">45-sahifa, 3-mashq.</div>
  <div class="xabar">Rahmat!</div>
  <div class="xabar">Havola: https://maktab.example.uz/uy-vazifalari/7-sinf/matematika</div>
  <div class="xabar">Ertaga ko'rishamiz.</div>
</div>
```

### 5. Fayllar ro'yxati · Qiyin

Fayllar ro'yxatini yozing: kengligi 300px, balandligi 150px, vertikal aylantiriladigan blok. Har qatorda chapda fayl nomi (uzun bo'lsa «…» bilan qisqarsin), o'ngda o'lchami (masalan, «2,4 MB», hech qachon qisqarmasin). Kamida 6 ta fayl. Maslahat: qator — `display: flex`, nom qismiga `flex: 1; min-width: 0`.

```solution html
<style>
  .fayllar { width: 300px; height: 150px; overflow-y: auto; border: 1px solid #cbd5e1; font-family: Arial; font-size: 14px; }
  .fayl { display: flex; gap: 10px; padding: 6px 10px; border-bottom: 1px solid #f1f5f9; }
  .nom { flex: 1; min-width: 0; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  .hajm { color: #64748b; white-space: nowrap; }
</style>
<div class="fayllar">
  <div class="fayl"><span class="nom">matematika_uy_vazifasi_noyabr.pdf</span><span class="hajm">2,4 MB</span></div>
  <div class="fayl"><span class="nom">rasm.png</span><span class="hajm">640 KB</span></div>
  <div class="fayl"><span class="nom">fizika_laboratoriya_ishi_hisobot_yakuniy_variant.docx</span><span class="hajm">1,1 MB</span></div>
  <div class="fayl"><span class="nom">taqdimot.pptx</span><span class="hajm">8,7 MB</span></div>
  <div class="fayl"><span class="nom">ona_tili_insho_mening_maktabim.txt</span><span class="hajm">12 KB</span></div>
  <div class="fayl"><span class="nom">video_dars_python_funksiyalar.mp4</span><span class="hajm">124 MB</span></div>
</div>
```
