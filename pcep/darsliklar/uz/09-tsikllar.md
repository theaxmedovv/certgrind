---
title: while va for tsikllari
section: 2.2
summary: while va for, range() ning uch shakli, break va continue, tsikldagi else, ichma-ich tsikllar va iteratsiyalarni sanash
minutes: 15
---

Tsikl bir xil ishni ko'p marta takrorlaydi. Imtihonda tsikl savollari odatda bitta narsani so'raydi: *«tsikl necha marta aylanadi va oxirida o'zgaruvchilar nimaga teng?»* Buni ishonchli hisoblash usulini shu darslikda o'rganamiz.

## while tsikli

`while` sharti rost bo'lgan **ekan**, blok takrorlanadi. Har aylanishdan oldin shart qaytadan tekshiriladi:

```python
i = 1
while i <= 3:
    print(i)
    i += 1
print("after:", i)
```

```output
1
2
3
after: 4
```

E'tibor bering: tsikldan keyin `i` 3 emas, 4 ga teng. Aynan `i = 4` bo'lganda shart yolg'on chiqib, tsikl to'xtadi.

Shart birinchi tekshiruvdayoq yolg'on bo'lsa, blok **bir marta ham** bajarilmaydi. Shart hech qachon yolg'on bo'lmasa, tsikl **cheksiz** aylanadi.

```python
n = 10
while n < 5:
    print("never")
print("n =", n)
```

```output
n = 10
```

## for tsikli va range()

`for` biror ketma-ketlikning (satr, ro'yxat, `range`) har bir elementini navbat bilan oladi. Sonlar ketma-ketligi uchun `range()` ishlatiladi:

| Yozuv | Ma'nosi | Elementlar |
|---|---|---|
| `range(5)` | 0 dan 5 gacha (5 kirmaydi) | 0, 1, 2, 3, 4 |
| `range(2, 8)` | 2 dan 8 gacha | 2, 3, 4, 5, 6, 7 |
| `range(2, 8, 2)` | 2 dan, qadam 2 | 2, 4, 6 |
| `range(5, 0, -2)` | 5 dan pastga, qadam −2 | 5, 3, 1 |

Asosiy qoida: **oxirgi qiymat (stop) hech qachon kirmaydi**. Agar qadam musbat bo'lib, boshlanish oxiridan katta yoki teng bo'lsa, `range` bo'sh bo'ladi.

```python
print(list(range(5)))
print(list(range(2, 8, 2)))
print(list(range(5, 0, -2)))
print(list(range(3, 3)), list(range(5, 1)))
```

```output
[0, 1, 2, 3, 4]
[2, 4, 6]
[5, 3, 1]
[] []
```

`for` bilan satr va ro'yxatni ham aylanib chiqish mumkin:

```python
for ch in "abc":
    print(ch, end=" ")
print()
for n in [10, 20, 30]:
    print(n * 2, end=" ")
print()
```

```output
a b c
20 40 60
```

## break va continue

- `break` tsikldan **darhol chiqadi**.
- `continue` joriy aylanishning qolgan qismini tashlab, **keyingi aylanishga** o'tadi.

```python
for n in range(1, 10):
    if n % 2 == 0:
        continue
    if n > 6:
        break
    print(n, end=" ")
print()
```

```output
1 3 5
```

Juft sonlar `continue` bilan o'tkazib yuborildi. `n = 7` da `break` tsiklni to'xtatdi.

Oxiri noma'lum tsikllar ko'pincha `while True` va `break` bilan yoziladi:

```python
total = 0
while True:
    total += 3
    if total > 10:
        break
print(total)
```

```output
12
```

## Tsikldagi else

Python'da tsikldan keyin ham `else` yozish mumkin. U tsikl **`break` siz, tabiiy ravishda** tugaganda bajariladi. Tsikl `break` bilan to'xtasa, `else` bajarilmaydi.

```python
for n in [3, 5, 7]:
    if n % 2 == 0:
        print("found even")
        break
else:
    print("no even numbers")
```

```output
no even numbers
```

`while` dagi `else` ham xuddi shunday ishlaydi. Tsikl bir marta ham aylanmasa ham, `else` bajariladi:

```python
i = 5
while i < 3:
    i += 1
else:
    print("else runs, i =", i)
```

```output
else runs, i = 5
```

## Tsikldan keyin tsikl o'zgaruvchisi

`for` tugagandan keyin tsikl o'zgaruvchisi **oxirgi olgan qiymatini** saqlab qoladi. Blok ichida unga yangi qiymat bersangiz, bu keyingi aylanishga ta'sir qilmaydi: `for` keyingi elementni baribir o'zi oladi.

```python
for i in range(3):
    i = i * 10
    print(i, end=" ")
print()
print(i)
```

```output
0 10 20
20
```

## Ichma-ich tsikllar

Ichki tsikl tashqi tsiklning **har bir aylanishida to'liq** bajariladi. Ichki tsikldagi `break` faqat **ichki** tsikldan chiqadi:

```python
for i in range(1, 4):
    for j in range(1, 4):
        if j > i:
            break
        print(i * j, end=" ")
    print()
```

```output
1
2 4
3 6 9
```

## Qanday yechiladi?

**Kuzatuv jadvali** (trace table) tuzing: har bir aylanishda tsikl o'zgaruvchisi va boshqa o'zgaruvchilar qiymatini yozib boring.

```python
count = 0
for i in range(2, 11, 3):
    count += i
print(count)
```

```output
15
```

| Aylanish | `i` | `count` |
|---|---|---|
| 1 | 2 | 2 |
| 2 | 5 | 7 |
| 3 | 8 | 15 |

`i = 11` ga yetmaydi, chunki stop kirmaydi. Javob: 15.

`while` uchun ham shu usul, faqat har aylanishdan **oldin** shartni tekshirishni unutmang:

```python
n = 10
steps = 0
while n > 1:
    n //= 2
    steps += 1
print(n, steps)
```

```output
1 3
```

`n`: 10 → 5 → 2 → 1. Uch aylanish, keyin `1 > 1` yolg'on.

**Iteratsiyalar sonini tez sanash.** Musbat qadamli `range(a, b, s)` da elementlar soni (b − a) / s ni **yuqoriga** yaxlitlash bilan topiladi. Masalan, `range(1, 10, 4)`: 9 / 4 = 2.25 → 3 ta element (1, 5, 9).

## Tuzoqlar

!!! warning "Ko'p uchraydigan xatolar"
    - `range(stop)` da stop kirmaydi: `range(3)` → 0, 1, 2.
    - `range(5, 1)` bo'sh, chunki qadam standart holatda +1.
    - Tsikldagi `else` faqat `break` bo'lmaganda bajariladi.
    - Ichki tsikldagi `break` tashqi tsiklni to'xtatmaydi.
    - `for` dan keyin tsikl o'zgaruvchisi oxirgi qiymatni saqlaydi. `while` hisoblagichi esa odatda chegaradan bitta ortiq bo'ladi.
    - `while` ichidagi `continue` dan **oldin** hisoblagichni o'zgartirishni unutsangiz, tsikl cheksiz aylanadi.

## O'zingizni tekshiring

```quiz
? Bu kod nechta yulduzcha (`*`) chop etadi?
| for i in range(1, 10, 4):
|     print("*")
- 2 ta
+ 3 ta
- 4 ta
- 9 ta
> `i` qiymatlari: 1, 5, 9. Keyingisi 13 bo'lardi, lekin u 10 dan katta.

? Bu kod nimani chiqaradi?
| i = 0
| while i < 5:
|     i += 2
| print(i)
- `4`
- `5`
+ `6`
- `8`
> `i`: 0 → 2 → 4 → 6. `6 < 5` yolg'on, tsikl to'xtaydi.

? Bu kod nimani chiqaradi?
| for x in range(4):
|     if x == 2:
|         break
| else:
|     x = 100
| print(x)
+ `2`
- `3`
- `100`
- `4`
> Tsikl `break` bilan to'xtadi, shuning uchun `else` bajarilmaydi va `x` 2 bo'lib qoladi.

? Bu kod nimani chiqaradi?
| total = 0
| for i in range(5):
|     if i == 3:
|         continue
|     total += i
| print(total)
- `10`
+ `7`
- `3`
- `6`
> 0 + 1 + 2 + 4 = 7. `i = 3` da `continue` qo'shishni o'tkazib yuboradi.

? Bu kod nimani chiqaradi?
| for ch in "hey":
|     print(ch * 2, end="")
+ `hheeyy`
- `heyhey`
- `hh ee yy`
- `hey`
> Har bir harf ikki marta takrorlanadi va `end=""` tufayli hammasi bir qatorda chiqadi.

? Bu kod nimani chiqaradi?
| n = 0
| for i in range(3):
|     for j in range(i):
|         n += 1
| print(n)
- `9`
- `6`
+ `3`
- `0`
> `i = 0` da ichki tsikl 0 marta, `i = 1` da 1 marta, `i = 2` da 2 marta aylanadi: 0 + 1 + 2 = 3.
```
