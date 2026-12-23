---
title: SVG grafika va Canvas
part: media
summary: SVG — vektor grafika; svg tegi, viewBox; shakllar — circle, rect, ellipse, line, polyline, polygon, path, text; to'ldirish va chegara; gradient; SVG va Canvas farqi; canvas tegi va JavaScript bilan chizish
minutes: 35
w3s: html5_svg html5_canvas
---

SVG (Scalable Vector Graphics) — shakllar yordamida chiziladigan rasm. Uni HTML kodi kabi yozamiz: «markazi shu yerda, radiusi shuncha bo'lgan doira». SVG rasm kattalashtirilganda buzilmaydi — shuning uchun logotip, belgi va diagrammalar uchun qulay. Canvas ham chizish uchun, lekin u JavaScript bilan ishlaydi.

## Qoidalar

1. SVG `<svg width=".." height="..">` tegi ichida chiziladi. Koordinatalar chap yuqori burchakdan boshlanadi: `x` o'ngga, `y` pastga oshadi.
2. Shakllar: doira `<circle>`, to'rtburchak `<rect>`, ellips `<ellipse>`, chiziq `<line>`, siniq chiziq `<polyline>`, ko'pburchak `<polygon>`, erkin shakl `<path>`, matn `<text>`.
3. `fill` — shakl ichining rangi, `stroke` — chegara rangi, `stroke-width` — chegara qalinligi.
4. Keyin yozilgan shakl oldingisining **ustida** chiziladi.
5. `viewBox="0 0 kenglik balandlik"` — SVG o'z koordinatalarini saqlagan holda istalgan o'lchamga moslashadi.
6. `<canvas>` faqat chizish maydoni; unga JavaScript chizadi. Bu darsda canvas kodi faqat ko'rish uchun (natija oynasida JavaScript ishlamaydi).

## Birinchi SVG: doira

```html
<svg width="120" height="120">
  <circle cx="60" cy="60" r="45" fill="gold" stroke="orange" stroke-width="6" />
</svg>
```

* `cx`, `cy` — doira markazi;
* `r` — radius;
* `fill="gold"` — ichi oltin rang;
* `stroke="orange" stroke-width="6"` — 6px to'q sariq chegara.

Shakllar odatda `/>` bilan yopiladi: ular ichida mazmun yo'q.

## Shakllar

### rect va ellipse

```html
<svg width="320" height="130">
  <rect x="10" y="10" width="140" height="80" fill="#3b82f6" stroke="#1e3a8a" stroke-width="3" />
  <rect x="170" y="10" width="140" height="80" rx="20" ry="20" fill="#22c55e" fill-opacity="0.6" />
  <ellipse cx="160" cy="110" rx="100" ry="15" fill="#f97316" />
</svg>
```

* `rect`: `x`, `y` — chap yuqori burchak; `width`, `height` — o'lcham; `rx`, `ry` — burchak yumaloqligi;
* `fill-opacity="0.6"` — ichi 60% to'q (yarim shaffof);
* `ellipse`: `rx` — gorizontal, `ry` — vertikal radius;
* ellips to'rtburchaklardan keyin yozilgani uchun ularning ustida turibdi.

### line, polyline va polygon

```html
<svg width="320" height="150">
  <line x1="10" y1="10" x2="150" y2="60" stroke="red" stroke-width="4" />
  <polyline points="10,140 50,90 90,120 130,70 170,100" fill="none" stroke="#7c3aed" stroke-width="3" />
  <polygon points="250,10 300,140 200,140" fill="#facc15" stroke="#a16207" stroke-width="2" />
</svg>
```

* `line`: `(x1, y1)` dan `(x2, y2)` gacha chiziq;
* `polyline`: `points` dagi nuqtalarni ketma-ket tutashtiradi (yopilmaydi). `fill="none"` — ichini bo'yamaslik;
* `polygon`: oxirgi nuqtani birinchisi bilan tutashtiradi — yopiq shakl (bu yerda uchburchak).

### path — erkin shakl

`<path>` ning `d` atributida chizish buyruqlari yoziladi:

| Buyruq | Ma'nosi |
|---|---|
| `M x y` | Qalamni ko'chirish (chizmasdan) |
| `L x y` | To'g'ri chiziq |
| `H x`, `V y` | Gorizontal, vertikal chiziq |
| `Q cx cy x y` | Egri chiziq (bitta tayanch nuqta) |
| `C ...` | Egri chiziq (ikkita tayanch nuqta) |
| `A ...` | Yoy |
| `Z` | Shaklni yopish |

```html
<svg width="300" height="120">
  <path d="M 10 100 L 60 20 L 110 100 Z" fill="#fca5a5" stroke="#b91c1c" stroke-width="2" />
  <path d="M 140 100 Q 200 0 260 100" fill="none" stroke="#2563eb" stroke-width="4" />
</svg>
```

* birinchi path: `M` bilan boshlanib, ikkita `L` chiziq, `Z` bilan yopilgan — uchburchak;
* ikkinchisi: `Q` egri chiziq — tayanch nuqta `(200, 0)` uni yuqoriga tortadi.

Katta buyruqlar (`L`) mutlaq koordinata, kichiklari (`l`) — oldingi nuqtaga nisbatan.

### text

```html
<svg width="300" height="90">
  <text x="10" y="40" font-size="32" font-family="Arial" fill="#0f766e">Salom, SVG!</text>
  <text x="10" y="75" font-size="18" fill="#64748b" stroke="#0f172a" stroke-width="0.5">Chegarali matn</text>
</svg>
```

`x`, `y` — matnning chap pastki nuqtasi (harflar shu chiziqda turadi).

## Gradient va viewBox

Gradient `<defs>` ichida bir marta yoziladi va `fill="url(#nomi)"` bilan ishlatiladi:

```html
<svg width="300" height="120">
  <defs>
    <linearGradient id="kun" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#facc15" />
      <stop offset="100%" stop-color="#ef4444" />
    </linearGradient>
  </defs>
  <rect x="10" y="10" width="280" height="100" rx="12" fill="url(#kun)" />
  <text x="150" y="70" font-size="28" fill="white" text-anchor="middle">Gradient</text>
</svg>
```

* `x1="0" x2="1"` — rang chapdan o'ngga o'zgaradi;
* `<stop>` — rang nuqtalari;
* `text-anchor="middle"` — matn `x` nuqtaga nisbatan markazda.

`viewBox` bilan SVG o'z koordinatalarini saqlagan holda kattalashadi yoki kichrayadi:

```html
<svg viewBox="0 0 100 100" style="width: 60px;">
  <circle cx="50" cy="50" r="40" fill="#8b5cf6" />
</svg>
<svg viewBox="0 0 100 100" style="width: 160px;">
  <circle cx="50" cy="50" r="40" fill="#8b5cf6" />
</svg>
```

Ikkala SVG ning kodi bir xil, faqat kengligi har xil — doira sifatini yo'qotmasdan kattalashdi.

## SVG va Canvas

| | SVG | Canvas |
|---|---|---|
| Qanday chiziladi | Teglar bilan (HTML kabi) | JavaScript bilan |
| Grafika turi | Vektor: kattalashtirsa buzilmaydi | Piksel: kattalashtirsa xiralashadi |
| Har bir shakl | Alohida element, CSS va hodisalar ishlaydi | Chizilgandan keyin faqat piksellar |
| Qachon qulay | Logotip, belgi, diagramma, xarita | O'yinlar, ko'p harakatli grafika, rasm bilan ishlash |

### canvas tegi

`<canvas>` — chizish maydoni. Uning o'zida hech narsa ko'rinmaydi, faqat o'lchami va chegarasi:

```html
<canvas id="maydon" width="280" height="100" style="border: 1px solid #94a3b8;">
  Brauzeringiz canvas'ni qo'llamaydi.
</canvas>
<p>Bu bo'sh canvas. Unga JavaScript chizadi.</p>
```

Canvas'ga chizish JavaScript bilan bo'ladi. Natija oynasida skriptlar ishlamaydi, shuning uchun kodni o'qib tushuning (JavaScript kursida o'zingiz yozasiz):

```htm
<canvas id="maydon" width="280" height="100"></canvas>
<script>
  const c = document.getElementById("maydon");
  const ctx = c.getContext("2d");      // 2D chizish vositasi

  ctx.fillStyle = "#3b82f6";            // to'ldirish rangi
  ctx.fillRect(10, 10, 100, 60);        // to'rtburchak: x, y, kenglik, balandlik

  ctx.beginPath();                      // yangi shakl
  ctx.arc(190, 50, 35, 0, 2 * Math.PI); // doira: markaz, radius, burchaklar
  ctx.strokeStyle = "red";
  ctx.lineWidth = 4;
  ctx.stroke();                         // chegarasini chizish

  ctx.font = "16px Arial";
  ctx.fillText("Canvas", 20, 90);       // matn
</script>
```

* `getContext("2d")` — chizish uchun «qalam» oladi;
* `fillRect` — to'ldirilgan to'rtburchak;
* `arc` va `stroke` — doira chegarasi;
* `fillText` — matn.

## Nima qilish kerak

1. Saytingiz uchun SVG logotip chizing: doira yoki yumaloq to'rtburchak ustida bosh harflaringiz (`<text>`).
2. Logotipga `viewBox` bering va uni sarlavhada 50px, pastki qismda 30px o'lchamda ishlating.
3. `<polyline>` bilan haftalik baholaringiz grafigini chizing.
4. `<path>` bilan oddiy uy shaklini chizing: uchburchak tom va to'rtburchak devor.
5. Natija oynasida `fill`, `stroke` va koordinatalarni o'zgartirib, nima o'zgarishini kuzating.

## O'zingizni tekshiring

```quiz
? SVG rasm kattalashtirilganda nima bo'ladi?
- Xiralashadi
+ Buzilmaydi, aniq qoladi
- Yo'qoladi
- Piksellarga bo'linadi

? Doira markazini qaysi atributlar beradi?
- `x`, `y`
+ `cx`, `cy`
- `x1`, `y1`
- `rx`, `ry`

? Shakl ichining rangi qaysi atributda?
+ `fill`
- `stroke`
- `color`
- `background`

? Yopiq ko'pburchak uchun qaysi teg?
- `<polyline>`
+ `<polygon>`
- `<line>`
- `<rect>`

? `<path d="M 10 10 L 50 50">` dagi `M` nima qiladi?
+ Qalamni chizmasdan ko'chiradi
- Chiziq chizadi
- Shaklni yopadi
- Matn yozadi

? Canvas'ga nima bilan chiziladi?
- Faqat HTML teglari bilan
- CSS bilan
+ JavaScript bilan
- `<svg>` ichida
```

## Topshiriqlar

### 1. Svetofor · Oson

SVG svetofor chizing: qora to'rtburchak (`rx="10"`) va uning ichida ustma-ust uchta doira — qizil, sariq, yashil.

```solution html
<svg width="100" height="250">
  <rect x="10" y="10" width="80" height="230" rx="10" fill="#1f2937" />
  <circle cx="50" cy="55" r="28" fill="red" />
  <circle cx="50" cy="125" r="28" fill="gold" />
  <circle cx="50" cy="195" r="28" fill="limegreen" />
</svg>
```

### 2. Bayroqcha · Oson

Uch rangli gorizontal bayroq chizing: uchta to'rtburchak ustma-ust (ko'k, oq, yashil), har biri 200×40, orasida ingichka qizil chiziqlar (`<line>`).

```solution html
<svg width="200" height="120">
  <rect x="0" y="0" width="200" height="40" fill="#0099b5" />
  <rect x="0" y="40" width="200" height="40" fill="white" />
  <rect x="0" y="80" width="200" height="40" fill="#1eb53a" />
  <line x1="0" y1="40" x2="200" y2="40" stroke="#ce1126" stroke-width="3" />
  <line x1="0" y1="80" x2="200" y2="80" stroke="#ce1126" stroke-width="3" />
</svg>
```

### 3. Baholar grafigi · O'rtacha

Hafta baholari grafigini chizing: kulrang o'qlar (`<line>`), 5 kunlik baholar `<polyline>` bilan (Du 4, Se 5, Chor 3, Pay 5, Ju 4 — baho qancha katta bo'lsa, nuqta shuncha yuqorida), har bir nuqtada kichik doira va pastda kun nomlari (`<text>`).

```solution html
<svg width="320" height="200">
  <line x1="30" y1="10" x2="30" y2="170" stroke="gray" />
  <line x1="30" y1="170" x2="310" y2="170" stroke="gray" />
  <polyline points="60,70 110,30 160,110 210,30 260,70" fill="none" stroke="#2563eb" stroke-width="3" />
  <circle cx="60" cy="70" r="5" fill="#2563eb" />
  <circle cx="110" cy="30" r="5" fill="#2563eb" />
  <circle cx="160" cy="110" r="5" fill="#2563eb" />
  <circle cx="210" cy="30" r="5" fill="#2563eb" />
  <circle cx="260" cy="70" r="5" fill="#2563eb" />
  <text x="50" y="190" font-size="12">Du</text>
  <text x="100" y="190" font-size="12">Se</text>
  <text x="145" y="190" font-size="12">Chor</text>
  <text x="200" y="190" font-size="12">Pay</text>
  <text x="252" y="190" font-size="12">Ju</text>
</svg>
```

### 4. Uycha · O'rtacha

`<path>` va `<rect>` bilan uy chizing: devor — to'rtburchak, tom — `path` bilan uchburchak (`Z` bilan yopilgan), eshik — kichik to'rtburchak, deraza — kvadrat. Hamma shakllarda `fill` va `stroke`.

```solution html
<svg width="220" height="200">
  <rect x="40" y="90" width="140" height="100" fill="#fde68a" stroke="#92400e" stroke-width="2" />
  <path d="M 30 90 L 110 20 L 190 90 Z" fill="#dc2626" stroke="#7f1d1d" stroke-width="2" />
  <rect x="95" y="130" width="30" height="60" fill="#92400e" stroke="#451a03" stroke-width="1" />
  <rect x="55" y="110" width="28" height="28" fill="#bfdbfe" stroke="#1e3a8a" stroke-width="2" />
</svg>
```

### 5. Moslashuvchan logotip · Qiyin

«Bilimdon» logotipini chizing:

* `viewBox="0 0 200 200"`, gradientli fon doirasi (`linearGradient`, ikki rang);
* doira ustida markazda oq «B» harfi (`text-anchor="middle"`, `font-size="110"`);
* doira atrofida 6px oq chegara;
* bir xil logotipni ikki o'lchamda ko'rsating: 48px va 150px kenglikda.

```solution html
<svg viewBox="0 0 200 200" style="width: 48px;">
  <defs>
    <linearGradient id="logo-fon" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#2563eb" />
      <stop offset="100%" stop-color="#7c3aed" />
    </linearGradient>
  </defs>
  <circle cx="100" cy="100" r="90" fill="url(#logo-fon)" stroke="white" stroke-width="6" />
  <text x="100" y="138" font-size="110" font-family="Arial" font-weight="bold" fill="white" text-anchor="middle">B</text>
</svg>
<svg viewBox="0 0 200 200" style="width: 150px;">
  <circle cx="100" cy="100" r="90" fill="url(#logo-fon)" stroke="white" stroke-width="6" />
  <text x="100" y="138" font-size="110" font-family="Arial" font-weight="bold" fill="white" text-anchor="middle">B</text>
</svg>
```
