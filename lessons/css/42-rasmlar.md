---
title: Rasmlarni bezash — yumaloq, kartochka, hover effektlari, modal va markazlash
part: advanced
summary: Rasmga chegara, yumaloq burchak, doira, kichik rasm (thumbnail) va havolali thumbnail; moslashuvchan rasm (max-width: 100%; height: auto); polaroid karta; rasm ustidagi matn; hover effektlari — kattalashish, qoplama (overlay), slayd; CSS-only modal oyna (checkbox va label); rasmni markazlash
minutes: 30
w3s: css3_images css3_images_effects css3_images_hover css3_images_modal css3_image_center
---

Rasmlar sahifaning eng ko'zga tashlanadigan qismi. Ularni chiroyli qilish uchun maxsus vositalar shart emas — `border`, `border-radius`, `box-shadow`, `position` va `transform` yetarli. Bu darsda rasmlarni bezash, hover effektlari, rasmni katta qilib ko'rsatadigan modal oyna va rasmni markazlash usullari o'rganiladi.

## Qoidalar

1. Rasm `<img>` — inline element. Uni blok sifatida markazlash uchun `display: block; margin: 0 auto;` yoki ota-elementga `text-align: center`.
2. Moslashuvchan rasm: `max-width: 100%; height: auto;` — rasm konteynerdan oshmaydi va nisbati buzilmaydi.
3. Yumaloq burchak — `border-radius: 8px`, doira — `border-radius: 50%` (rasm kvadrat bo'lishi kerak).
4. Rasm ustiga matn yoki qoplama qo'yish: o'rovchi element `position: relative`, matn `position: absolute`.
5. Hover'da kattalashish rasm chegarasidan chiqmasligi uchun o'rovchiga `overflow: hidden`, rasmga `transform: scale()` va `transition`.
6. CSS-only modal: yashirin `checkbox`, uni ochuvchi `<label for="...">` va `input:checked ~ .modal { display: flex; }` qoidasi. Yopish uchun ham `label` ishlatiladi.
7. Rasmning pastki qismida ortiqcha bo'shliq ko'rinsa — bu inline elementning matn qatori joyi; `display: block` yoki `vertical-align: middle` uni yo'qotadi.

## Chegara, burchak, thumbnail

```html
<style>
  .r { width: 120px; height: 90px; object-fit: cover; margin: 6px; vertical-align: middle; }
  .chegara { border: 4px solid #0f172a; }
  .yumaloq { border-radius: 12px; }
  .doira { width: 90px; height: 90px; border-radius: 50%; }
  .thumb { padding: 4px; border: 1px solid #cbd5e1; border-radius: 6px; background: white; }
  a .thumb { transition: box-shadow 0.2s, border-color 0.2s; }
  a:hover .thumb, a:focus-visible .thumb { border-color: #2563eb; box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.3); }
</style>
<img class="r chegara" src="/static/img/frontend/manzara.svg" alt="Manzara">
<img class="r yumaloq" src="/static/img/frontend/manzara.svg" alt="Manzara">
<img class="r doira" src="/static/img/frontend/avatar.svg" alt="Profil rasmi">
<a href="/static/img/frontend/manzara.svg"><img class="r thumb" src="/static/img/frontend/manzara.svg" alt="Manzara — kattasini ochish"></a>
```

* `object-fit: cover` — rasm berilgan o'lchamga nisbatini saqlab kesiladi (43-darsda batafsil);
* thumbnail — kichik rasm atrofida oq «ramka» (padding + chegara); havola ichida bo'lgani uchun bosilsa katta rasm ochiladi.

## Polaroid va rasm ustidagi matn

```html
<style>
  .polaroid { display: inline-block; width: 200px; margin: 8px; background: white; box-shadow: 0 4px 10px rgba(0, 0, 0, 0.15); vertical-align: top; }
  .polaroid img { display: block; width: 100%; height: auto; }
  .polaroid p { margin: 0; padding: 10px; text-align: center; font: 14px Arial; }
  .ustida { position: relative; display: inline-block; width: 220px; margin: 8px; vertical-align: top; }
  .ustida img { display: block; width: 100%; height: auto; border-radius: 8px; }
  .ustida .yozuv { position: absolute; left: 0; right: 0; bottom: 0; padding: 10px; border-radius: 0 0 8px 8px;
                   background: linear-gradient(transparent, rgba(0, 0, 0, 0.7)); color: white; font: bold 15px Arial; }
  .ustida .belgi { position: absolute; top: 8px; right: 8px; padding: 2px 8px; border-radius: 999px; background: #dc2626; color: white; font: 12px Arial; }
</style>
<div class="polaroid">
  <img src="/static/img/frontend/manzara.svg" alt="Tog' manzarasi">
  <p>Chimyon, 2026</p>
</div>
<div class="ustida">
  <img src="/static/img/frontend/manzara.svg" alt="Tog' manzarasi">
  <span class="belgi">Yangi</span>
  <div class="yozuv">Tog'larga sayohat</div>
</div>
```

* polaroid — oq karta, ichida rasm (`display: block` — pastki bo'shliqsiz) va izoh;
* ikkinchi kartada matn rasm ustida: o'rovchi `relative`, yozuv va belgi `absolute`; yozuv ostidagi gradient matnni o'qiladigan qiladi.

## Hover effektlari

```html
<style>
  .h { position: relative; display: inline-block; width: 180px; height: 120px; margin: 6px; overflow: hidden; border-radius: 10px; vertical-align: top; }
  .h img { display: block; width: 100%; height: 100%; object-fit: cover; transition: transform 0.4s, filter 0.4s; }
  .zoom:hover img { transform: scale(1.15); }
  .qoplama .q { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center;
                background: rgba(37, 99, 235, 0.75); color: white; font: bold 16px Arial; opacity: 0; transition: opacity 0.3s; }
  .qoplama:hover .q { opacity: 1; }
  .slayd .q { position: absolute; left: 0; right: 0; bottom: 0; padding: 10px; background: rgba(15, 23, 42, 0.85); color: white; font: 13px Arial;
              transform: translateY(100%); transition: transform 0.3s ease-out; }
  .slayd:hover .q { transform: translateY(0); }
  .kulrang img { filter: grayscale(1); }
  .kulrang:hover img { filter: none; }
</style>
<div class="h zoom"><img src="/static/img/frontend/manzara.svg" alt="Manzara — kattalashish"></div>
<div class="h qoplama"><img src="/static/img/frontend/manzara.svg" alt="Manzara — qoplama"><div class="q">Ko'rish</div></div>
<div class="h slayd"><img src="/static/img/frontend/manzara.svg" alt="Manzara — slayd"><div class="q">Pastdan chiqadigan izoh</div></div>
<div class="h kulrang"><img src="/static/img/frontend/manzara.svg" alt="Manzara — rangga kirish"></div>
```

* **kattalashish** — rasm kattalashadi, lekin `overflow: hidden` uni ramkadan chiqarmaydi;
* **qoplama** — yarim shaffof rangli qatlam va matn `opacity` bilan paydo bo'ladi;
* **slayd** — izoh `translateY(100%)` bilan ramka ostida yashiringan, hover'da yuqoriga chiqadi;
* **rangga kirish** — rasm kulrang, hover'da rangli bo'ladi (`filter` — 43-dars).

## Modal oyna (faqat CSS)

Rasmni bosing — u katta bo'lib ochiladi. Yopish uchun × ni yoki qora fonni bosing:

```html
<style>
  body { min-height: 340px; }
  .modal-tugma { display: none; }
  .kichik { width: 160px; border-radius: 8px; cursor: zoom-in; transition: opacity 0.2s; }
  .kichik:hover { opacity: 0.8; }
  .modal { display: none; position: fixed; inset: 0; z-index: 10; align-items: center; justify-content: center; flex-direction: column; background: rgba(0, 0, 0, 0.85); }
  .modal-tugma:checked ~ .modal { display: flex; }
  .modal .fon { position: absolute; inset: 0; cursor: zoom-out; }
  .modal img { position: relative; max-width: 90%; max-height: 75%; border-radius: 8px; animation: kattalash 0.3s; }
  .modal p { position: relative; color: #e2e8f0; font: 14px Arial; }
  .modal .yop { position: absolute; top: 10px; right: 18px; color: white; font: bold 32px Arial; cursor: pointer; }
  @keyframes kattalash { from { transform: scale(0.6); opacity: 0; } to { transform: scale(1); opacity: 1; } }
</style>
<input type="checkbox" id="m1" class="modal-tugma">
<label for="m1"><img class="kichik" src="/static/img/frontend/manzara.svg" alt="Tog' manzarasi — kattalashtirish uchun bosing"></label>
<div class="modal">
  <label for="m1" class="fon" aria-label="Yopish"></label>
  <img src="/static/img/frontend/manzara.svg" alt="Tog' manzarasi">
  <p>Tog' manzarasi</p>
  <label for="m1" class="yop" aria-label="Yopish">×</label>
</div>
```

Qanday ishlaydi:

1. `checkbox` yashirin (`display: none`), uni `<label for="m1">` boshqaradi: label bosilsa, checkbox belgilanadi yoki belgisi olinadi;
2. kichik rasm label ichida — rasm bosilsa checkbox belgilanadi;
3. `.modal-tugma:checked ~ .modal` — checkbox belgilangan bo'lsa, undan keyingi `.modal` ko'rinadi (`~` — qo'shni kombinator, 19-dars);
4. yopish uchun yana ikkita label: × belgisi va butun qora fon (`.fon`) — ular checkbox belgisini oladi va modal yashirinadi.

Boshqa usul — `:target` psevdo-klassi: `<a href="#modal">` bosilganda `#modal:target { display: flex; }` ishlaydi. Haqiqiy saytlarda modal odatda `<dialog>` va JavaScript bilan qilinadi.

## Rasmni markazlash

```html
<style>
  .m { border: 1px dashed #94a3b8; margin-bottom: 8px; padding: 6px; }
  .m img { width: 80px; }
  .blok img { display: block; margin: 0 auto; }
  .matnli { text-align: center; }
  .flex { display: flex; justify-content: center; align-items: center; height: 120px; }
</style>
<div class="m blok"><img src="/static/img/frontend/olma.svg" alt="Olma"></div>
<div class="m matnli"><img src="/static/img/frontend/olma.svg" alt="Olma"></div>
<div class="m flex"><img src="/static/img/frontend/olma.svg" alt="Olma"></div>
```

* `display: block; margin: 0 auto` — rasm blokka aylanib, ikki yondagi teng margin bilan markazga keldi (rasmning kengligi bo'lishi kerak);
* `text-align: center` — ota-elementda: inline rasm matn kabi markazlandi;
* flex — gorizontal va vertikal markaz birga (18-dars).

## Nima qilish kerak

1. Sayt rasmlariga umumiy qoida bering: `img { max-width: 100%; height: auto; display: block; }`.
2. Hover effektli rasmlar uchun o'rovchi blok (`overflow: hidden`, `position: relative`) yasang.
3. Rasm ustidagi matn o'qilishi uchun qorong'i gradient qatlam qo'ying.
4. Har bir rasmga mazmunli `alt` yozing; bezak rasmlariga `alt=""`.
5. Modalni sinab ko'ring: ochish, × bilan yopish va fonni bosib yopish ishlashi kerak.

## O'zingizni tekshiring

```quiz
? Rasm konteynerdan oshmasligi va nisbati buzilmasligi uchun?
- `width: 100%; height: 100%;`
+ `max-width: 100%; height: auto;`
- `overflow: hidden;`
- `object-fit: fill;`

? Hover'da kattalashgan rasm ramkadan chiqmasligi uchun o'rovchiga nima beriladi?
- `position: fixed;`
+ `overflow: hidden;`
- `z-index: 1;`
- `display: inline;`

? Rasm ostidagi ortiqcha bo'shliqni yo'qotish uchun?
- `margin-bottom: -4px;` har doim
+ `display: block;` (yoki `vertical-align: middle;`)
- `padding: 0;`
- `line-height: 0;` faqat ota-elementga

? CSS-only modalda `.tugma:checked ~ .modal` dagi `~` nima?
- Bola kombinatori
+ Keyingi qo'shni elementlar kombinatori
- Atribut selektori
- Psevdo-element

? Rasmni markazlash uchun qaysi usul ishlamaydi?
- `display: block; margin: 0 auto;`
- Ota-elementga `text-align: center;`
- Ota-elementga `display: flex; justify-content: center;`
+ Rasmga faqat `text-align: center;`
```

## Topshiriqlar

### 1. Profil kartasi · Oson

`avatar.svg` ni 100×100px doira qilib, 3px oq chegara va soya bilan markazda ko'rsating. Ostida markazda ism.

```solution html
<style>
  .profil { width: 200px; padding: 16px; text-align: center; background: #f1f5f9; border-radius: 12px; font-family: Arial; }
  .profil img { width: 100px; height: 100px; border-radius: 50%; border: 3px solid white; box-shadow: 0 2px 8px rgba(0, 0, 0, 0.2); }
</style>
<div class="profil">
  <img src="/static/img/frontend/avatar.svg" alt="Aziza Karimova">
  <h3>Aziza Karimova</h3>
</div>
```

### 2. Polaroid · Oson

Uchta polaroid karta yasang (`manzara.svg`, `olma.svg`, `mushuk.svg`): oq fon, soya, rasm to'liq kenglikda, ostida izoh. Ikkinchisi `rotate(3deg)`, uchinchisi `rotate(-3deg)`.

```solution html
<style>
  .polaroid { display: inline-block; width: 150px; margin: 10px; padding: 8px 8px 0; background: white; box-shadow: 0 3px 10px rgba(0, 0, 0, 0.2); vertical-align: top; }
  .polaroid img { display: block; width: 100%; height: 110px; object-fit: cover; }
  .polaroid p { margin: 0; padding: 8px 0; text-align: center; font: 13px Arial; }
  .polaroid:nth-child(2) { transform: rotate(3deg); }
  .polaroid:nth-child(3) { transform: rotate(-3deg); }
</style>
<div>
  <div class="polaroid"><img src="/static/img/frontend/manzara.svg" alt="Manzara"><p>Manzara</p></div>
  <div class="polaroid"><img src="/static/img/frontend/olma.svg" alt="Olma"><p>Olma</p></div>
  <div class="polaroid"><img src="/static/img/frontend/mushuk.svg" alt="Mushuk"><p>Mushuk</p></div>
</div>
```

### 3. Qoplamali galereya kartasi · O'rtacha

200×140px karta: rasm butun kartani qoplaydi (`object-fit: cover`). Hover'da rasm 1.1 marta kattalashadi va ustida yashil yarim shaffof qoplama ichida «Batafsil» yozuvi paydo bo'ladi.

```solution html
<style>
  .karta { position: relative; width: 200px; height: 140px; overflow: hidden; border-radius: 10px; }
  .karta img { width: 100%; height: 100%; object-fit: cover; transition: transform 0.4s; }
  .karta .q { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; background: rgba(22, 163, 74, 0.75); color: white; font: bold 16px Arial; opacity: 0; transition: opacity 0.3s; }
  .karta:hover img { transform: scale(1.1); }
  .karta:hover .q { opacity: 1; }
</style>
<div class="karta">
  <img src="/static/img/frontend/manzara.svg" alt="Manzara">
  <div class="q">Batafsil</div>
</div>
```

### 4. Slayd izohli rasm · O'rtacha

Rasm ostidan hover'da sarlavha va qisqa matnli izoh paneli chiqsin: panel `translateY(100%)` bilan yashirin, hover'da `translateY(0)`, 0.3s. O'rovchida `overflow: hidden`.

```solution html
<style>
  .r { position: relative; width: 240px; height: 160px; overflow: hidden; border-radius: 10px; font-family: Arial; }
  .r img { width: 100%; height: 100%; object-fit: cover; }
  .izoh { position: absolute; left: 0; right: 0; bottom: 0; padding: 10px 12px; background: rgba(0, 0, 0, 0.8); color: white; transform: translateY(100%); transition: transform 0.3s; }
  .izoh h4 { margin: 0 0 4px; }
  .izoh p { margin: 0; font-size: 13px; }
  .r:hover .izoh { transform: translateY(0); }
</style>
<div class="r">
  <img src="/static/img/frontend/manzara.svg" alt="Tog' manzarasi">
  <div class="izoh"><h4>Chimyon</h4><p>Toshkentdan 80 km uzoqlikda</p></div>
</div>
```

### 5. Ikki rasmli modal galereya · Qiyin

Ikkita kichik rasm (`mushuk.svg`, `olma.svg`) yasang. Har biri bosilganda o'z modal oynasida katta bo'lib ochilsin (har biri uchun alohida checkbox: `m-mushuk`, `m-olma`). Modal: qora yarim shaffof fon, markazda rasm (max 80%), ostida izoh, o'ng yuqorida × yopish tugmasi, fonni bosganda ham yopilsin.

```solution html
<style>
  body { min-height: 340px; }
  .t { display: none; }
  .kichik { width: 120px; margin: 4px; border-radius: 8px; cursor: zoom-in; }
  .modal { display: none; position: fixed; inset: 0; z-index: 10; flex-direction: column; align-items: center; justify-content: center; background: rgba(0, 0, 0, 0.85); }
  #m-mushuk:checked ~ .mushuk, #m-olma:checked ~ .olma { display: flex; }
  .modal .fon { position: absolute; inset: 0; }
  .modal img { position: relative; max-width: 80%; max-height: 70%; }
  .modal p { position: relative; color: white; font-family: Arial; }
  .modal .yop { position: absolute; top: 8px; right: 16px; color: white; font: bold 30px Arial; cursor: pointer; }
</style>
<input type="checkbox" id="m-mushuk" class="t">
<input type="checkbox" id="m-olma" class="t">
<label for="m-mushuk"><img class="kichik" src="/static/img/frontend/mushuk.svg" alt="Mushuk — kattalashtirish"></label>
<label for="m-olma"><img class="kichik" src="/static/img/frontend/olma.svg" alt="Olma — kattalashtirish"></label>
<div class="modal mushuk">
  <label for="m-mushuk" class="fon" aria-label="Yopish"></label>
  <img src="/static/img/frontend/mushuk.svg" alt="Mushuk">
  <p>Mushuk</p>
  <label for="m-mushuk" class="yop" aria-label="Yopish">×</label>
</div>
<div class="modal olma">
  <label for="m-olma" class="fon" aria-label="Yopish"></label>
  <img src="/static/img/frontend/olma.svg" alt="Olma">
  <p>Olma</p>
  <label for="m-olma" class="yop" aria-label="Yopish">×</label>
</div>
```
