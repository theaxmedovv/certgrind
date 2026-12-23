---
title: CSS animatsiya — @keyframes va animation xususiyatlari
part: advanced
summary: Transition va animatsiya farqi; @keyframes (from/to va foizlar); animation-name, animation-duration, animation-delay (manfiy kechikish), animation-iteration-count (infinite), animation-direction (reverse, alternate), animation-timing-function, animation-fill-mode (forwards, backwards, both), animation-play-state; qisqa yozuv; yuklanish belgisi, pulsatsiya, silkinish
minutes: 30
w3s: css3_animations css3_animations_timing css3_animations_properties
---

Transition faqat ikki holat orasida, biror o'zgarish bo'lganda ishlaydi. **Animatsiya** esa o'zi boshlanadi (sahifa ochilishi bilan), istalgancha oraliq bosqichga ega bo'ladi va cheksiz takrorlanishi mumkin. Animatsiya ikki qismdan iborat: `@keyframes` — nima bo'lishi (bosqichlar), va `animation` — qaysi elementda, qancha vaqt, necha marta.

## Qoidalar

1. `@keyframes nomi { from { ... } to { ... } }` — boshlanish va tugash holatlari. Ko'proq bosqich uchun foizlar: `0% { } 50% { } 100% { }`.
2. Elementga `animation-name: nomi;` va `animation-duration: 2s;` beriladi. Davomiylik berilmasa (standart `0s`), animatsiya ko'rinmaydi.
3. `animation-iteration-count` — necha marta: `3` yoki `infinite` (cheksiz).
4. `animation-direction` — yo'nalish: `normal`, `reverse` (teskari), `alternate` (oldinga-orqaga), `alternate-reverse`.
5. `animation-delay` — kechikish. **Manfiy** kechikish (`-1s`) animatsiyani go'yo 1 soniya oldin boshlangandek o'rtasidan boshlaydi.
6. `animation-fill-mode` — animatsiyadan oldin va keyin element qanday turadi: `forwards` (oxirgi holatda qoladi), `backwards` (kechikish paytida birinchi holatni oladi), `both`.
7. Qisqa yozuv: `animation: nomi davomiylik egri kechikish takror yo'nalish to'ldirish;` — masalan, `animation: siljish 2s ease-in-out 0.5s infinite alternate;`. `animation-play-state: paused` — to'xtatib qo'yadi.

## Birinchi animatsiya

```html
<style>
  @keyframes rang { from { background: #ef4444; } to { background: #3b82f6; } }
  @keyframes yur {
    0%   { transform: translateX(0); background: #ef4444; }
    25%  { transform: translateX(150px); background: #f59e0b; }
    50%  { transform: translateX(150px) translateY(40px); background: #22c55e; }
    75%  { transform: translateY(40px); background: #3b82f6; }
    100% { transform: translateX(0); background: #ef4444; }
  }
  .b { width: 50px; height: 50px; border-radius: 8px; margin: 8px 0; }
  .bir { animation-name: rang; animation-duration: 2s; animation-iteration-count: infinite; }
  .ikki { animation: yur 4s infinite; }
</style>
<div class="b bir"></div>
<div style="height: 100px;"><div class="b ikki"></div></div>
```

* birinchi blok: `from` dan `to` ga — qizildan ko'kka, 2 soniyada, cheksiz (oxirida keskin qizilga qaytadi);
* ikkinchi blok: 5 ta bosqich — to'rtburchak yo'l bo'ylab yuradi va har burchakda rangini almashtiradi.

## Yo'nalish, takror va kechikish

```html
<style>
  @keyframes sur { from { transform: translateX(0); } to { transform: translateX(200px); } }
  .y { position: relative; height: 26px; margin: 4px 0; font: 11px/26px Arial; }
  .y div { position: absolute; left: 0; top: 3px; width: 20px; height: 20px; border-radius: 50%; background: #8b5cf6; animation: sur 2s infinite linear; }
  .y span { position: absolute; left: 240px; color: #475569; }
</style>
<div class="y"><div></div><span>normal</span></div>
<div class="y"><div style="animation-direction: reverse;"></div><span>reverse</span></div>
<div class="y"><div style="animation-direction: alternate;"></div><span>alternate</span></div>
<div class="y"><div style="animation-iteration-count: 2;"></div><span>2 marta va to'xtaydi</span></div>
<div class="y"><div style="animation-delay: 1s;"></div><span>delay 1s</span></div>
<div class="y"><div style="animation-delay: -1s;"></div><span>delay -1s (o'rtadan)</span></div>
```

* `alternate` — bir yo'nalishda borib, keyingi aylanishda orqaga qaytadi: keskin sakrash yo'q;
* `2` — ikki marta yugurib, asl joyiga qaytib to'xtaydi;
* `-1s` — sahifa ochilganda shar allaqachon yo'lning yarmida: bir nechta elementni har xil fazada boshlash uchun qulay.

## fill-mode

Natija oynasi ochilganda bloklarni kuzating (qayta ko'rish uchun darsni yangilang):

```html
<style>
  @keyframes kel { from { opacity: 0.2; transform: translateX(0); background: #f59e0b; } to { opacity: 1; transform: translateX(160px); background: #16a34a; } }
  .f { width: 120px; padding: 6px; margin: 6px 0; color: white; font: 11px Arial; background: #64748b; animation: kel 1.5s 1s; }
</style>
<div class="f">none</div>
<div class="f" style="animation-fill-mode: forwards;">forwards</div>
<div class="f" style="animation-fill-mode: backwards;">backwards</div>
<div class="f" style="animation-fill-mode: both;">both</div>
```

| fill-mode | Kechikish paytida (1s) | Tugagandan keyin |
|---|---|---|
| `none` | o'z uslubi (kulrang) | o'z uslubiga qaytadi |
| `forwards` | o'z uslubi | **oxirgi** bosqichda qoladi (yashil, o'ngda) |
| `backwards` | **birinchi** bosqich (sariq, xira) | o'z uslubiga qaytadi |
| `both` | birinchi bosqich | oxirgi bosqichda qoladi |

Paydo bo'lish animatsiyalari uchun ko'pincha `both` kerak: element kutayotganda ko'rinmaydi va tugagandan keyin ko'rinib qoladi.

## Tayyor animatsiyalar

```html
<style>
  @keyframes aylan { to { transform: rotate(360deg); } }
  @keyframes puls { 0%, 100% { transform: scale(1); } 50% { transform: scale(1.15); } }
  @keyframes silkin { 0%, 100% { transform: translateX(0); } 20%, 60% { transform: translateX(-8px); } 40%, 80% { transform: translateX(8px); } }
  @keyframes sakra { 0%, 100% { transform: translateY(0); } 50% { transform: translateY(-14px); } }
  .q { display: inline-block; margin: 14px; vertical-align: middle; }
  .spinner { width: 34px; height: 34px; border: 4px solid #e2e8f0; border-top-color: #2563eb; border-radius: 50%; animation: aylan 0.8s linear infinite; }
  .yurak { font-size: 34px; animation: puls 1s ease-in-out infinite; }
  .xato { padding: 8px 12px; border: 2px solid #dc2626; border-radius: 6px; font-family: Arial; animation: silkin 0.5s 3; }
  .nuqta { width: 12px; height: 12px; margin: 0 3px; border-radius: 50%; background: #16a34a; display: inline-block; animation: sakra 0.9s infinite; }
  .nuqta:nth-child(2) { animation-delay: 0.15s; }
  .nuqta:nth-child(3) { animation-delay: 0.3s; }
  .toxta:hover { animation-play-state: paused; }
</style>
<div class="q spinner toxta"></div>
<div class="q yurak">❤️</div>
<div class="q xato">Parol noto'g'ri</div>
<div class="q"><span class="nuqta"></span><span class="nuqta"></span><span class="nuqta"></span></div>
```

* **spinner** — `linear` va `infinite` bilan bir tekis aylanadi; ustiga kelsangiz `paused` bilan to'xtaydi;
* **puls** — `0%, 100%` bir qatorda: boshlanish va tugash bir xil, shuning uchun takrorlanish silliq;
* **silkinish** — 3 marta, xato xabariga diqqat tortish uchun;
* **uch nuqta** — bitta animatsiya, lekin har biri boshqa kechikish bilan: to'lqin effekti.

## Nima qilish kerak

1. `@keyframes` nomini mazmunli qo'ying (`aylan`, `paydo-bol`) va uni `animation` da xuddi shunday yozing.
2. Cheksiz takrorlanadigan animatsiyada boshlanish va tugash holatlarini bir xil qiling yoki `alternate` ishlating.
3. Paydo bo'lish effektlarida `animation-fill-mode: both` qo'llang.
4. Faqat `transform` va `opacity` ni animatsiya qilishga harakat qiling — tez va silliq ishlaydi.
5. `@media (prefers-reduced-motion: reduce)` ichida animatsiyalarni o'chiring yoki kamaytiring (31-dars).

## O'zingizni tekshiring

```quiz
? Animatsiya bosqichlari qaysi qoida bilan yoziladi?
- `@animation`
+ `@keyframes`
- `@media`
- `@transition`

? Animatsiya cheksiz takrorlanishi uchun?
- `animation-repeat: always;`
+ `animation-iteration-count: infinite;`
- `animation-loop: true;`
- `animation-count: 0;`

? Animatsiya tugagach element oxirgi holatda qolishi uchun?
- `animation-fill-mode: backwards;`
+ `animation-fill-mode: forwards;`
- `animation-play-state: paused;`
- `animation-direction: reverse;`

? `animation-direction: alternate;` nima qiladi?
- Animatsiyani teskari boshlaydi
+ Har ikkinchi aylanishda orqaga qaytib o'ynaydi
- Ikki animatsiyani almashtiradi
- Animatsiyani to'xtatadi

? `animation-delay: -2s;` nimani anglatadi?
- Animatsiya 2 soniya kechikadi
+ Animatsiya 2 soniyasi o'tgan holatdan boshlanadi
- Animatsiya 2 soniya oldin tugaydi
- Xato qiymat

? `animation: puls 1s;` yozilgan, lekin `@keyframes puls` yo'q. Natija?
+ Animatsiya ishlamaydi
- Standart animatsiya o'ynaydi
- Element yo'qoladi
- Sahifa ochilmaydi
```

## Topshiriqlar

### 1. Pulsatsiya qiluvchi nuqta · Oson

Yashil 16px li doira yasang: u 1.5 soniyada `scale(1)` dan `scale(1.5)` ga kattalashib, xiralashib (`opacity: 0.4`) qaytsin, cheksiz, `alternate`.

```solution html
<style>
  @keyframes puls { from { transform: scale(1); opacity: 1; } to { transform: scale(1.5); opacity: 0.4; } }
  .nuqta { width: 16px; height: 16px; margin: 10px; border-radius: 50%; background: #22c55e; animation: puls 1.5s ease-in-out infinite alternate; }
</style>
<div class="nuqta"></div>
```

### 2. Aylanuvchi yuklanish belgisi · Oson

40px li spinner yasang: 4px kulrang chegara, tepa chegarasi ko'k, 1 soniyada bir tekis (`linear`) cheksiz aylansin.

```solution html
<style>
  @keyframes aylan { to { transform: rotate(360deg); } }
  .spinner { width: 40px; height: 40px; border: 4px solid #e2e8f0; border-top-color: #2563eb; border-radius: 50%; box-sizing: border-box; animation: aylan 1s linear infinite; }
</style>
<div class="spinner" role="status" aria-label="Yuklanmoqda"></div>
```

### 3. Paydo bo'luvchi kartalar · O'rtacha

Uchta karta sahifa ochilganda pastdan (`translateY(20px)`, `opacity: 0`) ko'tarilib paydo bo'lsin: 0.6s, ikkinchisi 0.2s, uchinchisi 0.4s kechikish bilan. Kechikish paytida ko'rinmasin va tugagach ko'rinib qolsin (`both`).

```solution html
<style>
  @keyframes kotaril { from { opacity: 0; transform: translateY(20px); } to { opacity: 1; transform: translateY(0); } }
  .karta { display: inline-block; width: 110px; padding: 14px; margin: 6px; border: 1px solid #e2e8f0; border-radius: 10px; animation: kotaril 0.6s ease-out both; }
  .karta:nth-child(2) { animation-delay: 0.2s; }
  .karta:nth-child(3) { animation-delay: 0.4s; }
</style>
<div>
  <div class="karta">HTML</div>
  <div class="karta">CSS</div>
  <div class="karta">Python</div>
</div>
```

### 4. Svetofor · O'rtacha

Uchta chiroq (qizil, sariq, yashil) bo'lgan svetofor yasang. Har chiroq 6 soniyalik bitta `@keyframes yon` animatsiyasi bilan navbatma-navbat yonsin (`opacity: 0.25` dan `1` ga): qizil kechikishsiz, sariq `-4s`, yashil `-2s` kechikish bilan. Animatsiyada 0%–30% yoniq, 33%–100% o'chiq.

```solution html
<style>
  @keyframes yon { 0%, 30% { opacity: 1; } 33%, 100% { opacity: 0.25; } }
  .svetofor { display: inline-flex; flex-direction: column; gap: 8px; padding: 10px; background: #1e293b; border-radius: 12px; }
  .chiroq { width: 40px; height: 40px; border-radius: 50%; animation: yon 6s infinite; }
  .qizil { background: #ef4444; }
  .sariq { background: #facc15; animation-delay: -4s; }
  .yashil { background: #22c55e; animation-delay: -2s; }
</style>
<div class="svetofor">
  <div class="chiroq qizil"></div>
  <div class="chiroq sariq"></div>
  <div class="chiroq yashil"></div>
</div>
```

### 5. Yozuv mashinkasi effekti · Qiyin

«Salom, CSS!» matni harfma-harf yozilayotgandek paydo bo'lsin: blok `ch` birligida `width: 0` dan `width: 11ch` ga `steps(11)` bilan 2 soniyada o'ssin (`overflow: hidden; white-space: nowrap;`, monospace shrift), `forwards` bilan to'liq qolsin. O'ng tomonda kursor (o'ng chegara) har 0.7 soniyada `step-end` bilan miltillab tursin (ikkinchi animatsiya, vergul bilan).

```solution html
<style>
  @keyframes yoz { from { width: 0; } to { width: 11ch; } }
  @keyframes kursor { 50% { border-color: transparent; } }
  .yozuv {
    width: 0;
    font: 28px monospace;
    white-space: nowrap;
    overflow: hidden;
    border-right: 3px solid #0f172a;
    animation: yoz 2s steps(11) forwards, kursor 0.7s step-end infinite;
  }
</style>
<p class="yozuv">Salom, CSS!</p>
```
