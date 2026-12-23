---
title: Ro'yxatlar (list)
section: 3.1
summary: Indekslash va kesish, ro'yxat metodlari, del, in, nusxa va havola, list comprehension va ichma-ich ro'yxatlar (matritsalar)
minutes: 18
---

Ro'yxat (list) Python'ning eng ko'p ishlatiladigan kolleksiyasi. Imtihonda ro'yxat savollari kesish (slicing), metodlar va «ikki o'zgaruvchi bitta ro'yxatga qarab turibdi» degan tuzoq atrofida aylanadi.

## Ro'yxat yaratish va indekslash

Ro'yxat kvadrat qavslarda yoziladi. Unda istalgan turdagi qiymatlar, hatto boshqa ro'yxatlar ham bo'lishi mumkin. Elementlar **0 dan** boshlab raqamlanadi. Manfiy indeks oxiridan sanaydi: `-1` oxirgi element.

```python
nums = [10, 20, 30, 40, 50]
print(nums[0], nums[-1], nums[2], len(nums))
```

```output
10 50 30 5
```

Mavjud bo'lmagan indeks `IndexError` beradi. Eng katta indeks `len(x) - 1`:

```python
nums = [10, 20, 30]
print(nums[3])
```

```output
Traceback (most recent call last):
  File "<kod>", line 2, in <module>
    print(nums[3])
          ~~~~^^^
IndexError: list index out of range
```

## Kesish (slicing)

`x[start:stop:step]` ro'yxatning bir qismini **yangi ro'yxat** sifatida qaytaradi. `start` kiradi, `stop` kirmaydi. Bo'sh qoldirilgan `start` boshini, bo'sh `stop` esa oxirini bildiradi. Manfiy `step` ro'yxatni teskari yo'nalishda o'qiydi.

```python
x = [0, 1, 2, 3, 4, 5]
print(x[1:4], x[:2], x[3:], x[-2:])
print(x[::2], x[::-1], x[4:1:-1], x[10:])
```

```output
[1, 2, 3] [0, 1] [3, 4, 5] [4, 5]
[0, 2, 4] [5, 4, 3, 2, 1, 0] [4, 3, 2] []
```

Oxirgi misolga qarang: kesishda chegaradan chiqish **xato bermaydi**, shunchaki bo'sh ro'yxat qaytadi.

## Ro'yxatni o'zgartirish va del

Ro'yxat **o'zgaruvchan** (mutable): elementni indeks orqali almashtirish mumkin. `del` elementni yoki butun bir kesimni o'chiradi:

```python
x = [1, 2, 3, 4]
x[0] = 100
del x[1]
print(x)
del x[1:]
print(x)
```

```output
[100, 3, 4]
[100]
```

`del x` (indekssiz) esa o'zgaruvchining o'zini o'chiradi. Undan keyin `x` ni ishlatsangiz, `NameError` chiqadi.

## Ro'yxat metodlari

| Metod | Nima qiladi | Qaytaradi |
|---|---|---|
| `append(v)` | oxiriga qo'shadi | `None` |
| `insert(i, v)` | `i` indeksdan oldin qo'yadi | `None` |
| `remove(v)` | birinchi `v` ni o'chiradi (yo'q bo'lsa `ValueError`) | `None` |
| `pop()` / `pop(i)` | oxirgi (yoki `i`-) elementni olib tashlaydi | o'sha element |
| `index(v)` | birinchi `v` ning indeksi (yo'q bo'lsa `ValueError`) | son |
| `count(v)` | `v` necha marta uchrashi | son |
| `sort()` | joyida o'sish tartibida saralaydi | `None` |
| `reverse()` | joyida teskari aylantiradi | `None` |

```python
a = [3, 1, 2]
a.append(5)
a.insert(0, 9)
print(a)
a.sort()
print(a)
a.reverse()
print(a)
print(a.index(3), a.pop(), a)
a.remove(9)
print(a)
```

```output
[9, 3, 1, 2, 5]
[1, 2, 3, 5, 9]
[9, 5, 3, 2, 1]
2 1 [9, 5, 3, 2]
[5, 3, 2]
```

`sort()` ro'yxatni **joyida** o'zgartiradi va `None` qaytaradi. Yangi saralangan ro'yxat kerak bo'lsa, `sorted()` funksiyasidan foydalaning:

```python
a = [3, 1, 2]
b = a.sort()
print(a, b, sorted([5, 4]))
```

```output
[1, 2, 3] None [4, 5]
```

Foydali funksiyalar va operatorlar: `len()`, `min()`, `max()`, `sum()`, `in`, `not in`.

```python
x = [4, 8, 15]
print(8 in x, 5 not in x, min(x), max(x), sum(x))
```

```output
True True 4 15 27
```

`insert` ning ikki xususiyati: indeks ro'yxat uzunligidan katta bo'lsa, element oxiriga qo'shiladi. Manfiy indeks bilan esa element shu pozitsiyadagi elementdan **oldin** qo'yiladi. `+` ikki ro'yxatni birlashtiradi, `*` esa takrorlaydi:

```python
x = [1, 2]
x.insert(10, 3)
x.insert(-1, 0)
print(x)
print(x + [9], [0] * 3)
```

```output
[1, 2, 0, 3]
[1, 2, 0, 3, 9] [0, 0, 0]
```

## Nusxa va havola

Bu imtihonning eng muhim mavzularidan biri. `b = a` ro'yxatdan nusxa **olmaydi**: ikkala nom **bitta ro'yxatga** qarab turadi. `b` orqali o'zgartirsangiz, `a` da ham ko'rinadi. Haqiqiy nusxa uchun `a[:]`, `a.copy()` yoki `list(a)` ishlatiladi.

```python
a = [1, 2, 3]
b = a
c = a[:]
b.append(4)
print(a, c)
```

```output
[1, 2, 3, 4] [1, 2, 3]
```

## Ro'yxat bo'ylab tsikl

Elementlarni o'qish uchun `for x in ro'yxat` kifoya. Elementlarni **o'zgartirish** kerak bo'lsa, indeks bo'yicha aylanish kerak:

```python
scores = [7, 3, 9]
total = 0
for s in scores:
    total += s
print(total)
for i in range(len(scores)):
    scores[i] *= 10
print(scores)
```

```output
19
[70, 30, 90]
```

## List comprehension

Ro'yxatni bitta qatorda qurish usuli: `[ifoda for x in ketma-ketlik if shart]`. `if` qismi ixtiyoriy.

```python
squares = [x * x for x in range(5)]
evens = [x for x in range(10) if x % 2 == 0]
print(squares, evens)
```

```output
[0, 1, 4, 9, 16] [0, 2, 4, 6, 8]
```

## Ichma-ich ro'yxatlar: matritsalar

Ro'yxat ichida ro'yxat — jadval yoki matritsa. `m[qator][ustun]` ko'rinishida murojaat qilinadi. Matritsani comprehension bilan quring: `[[0] * 2] * 2` ko'rinishidagi yozuv **bitta ichki ro'yxatni ikki marta** joylaydi, shuning uchun bitta qatorni o'zgartirsangiz, ikkalasi ham o'zgaradi.

```python
m = [[1, 2, 3], [4, 5, 6]]
print(m[1][2], len(m), len(m[0]))
grid = [[0] * 2 for i in range(2)]
grid[0][0] = 1
bad = [[0] * 2] * 2
bad[0][0] = 1
print(grid, bad)
```

```output
6 2 3
[[1, 0], [0, 0]] [[1, 0], [1, 0]]
```

## Qanday yechiladi?

**Kesish savollarida** ro'yxat ostiga ikkala indeksni yozib oling:

```text
 qiymat:   5   10   15   20   25
 indeks:   0    1    2    3    4
 manfiy:  -5   -4   -3   -2   -1
```

Keyin `start` dan boshlab `step` qadam bilan yuring va `stop` ga **yetmasdan** to'xtang:

```python
x = [5, 10, 15, 20, 25]
print(x[-1:1:-2])
print(x[1:-1])
```

```output
[25, 15]
[10, 15, 20]
```

`x[-1:1:-2]`: 4-indeksdan (25) boshlab, ikki qadam orqaga, 2-indeks (15). Keyingi 0-indeks bo'lardi, lekin u stop (1) dan o'tib ketadi. `x[1:-1]`: 1-indeksdan 4-indeksgacha (4 kirmaydi).

**Havola savollarida** har bir nomdan strelka chizing: qaysi nomlar bir xil ro'yxatga qarab turibdi? `=` strelka qo'shadi, `[:]` va `copy()` esa yangi ro'yxat yaratadi.

## Tuzoqlar

!!! warning "Ko'p uchraydigan xatolar"
    - `x[len(x)]` → `IndexError`, lekin `x[2:100]` xato bermaydi.
    - `sort()`, `append()`, `insert()`, `reverse()` `None` qaytaradi: `x = x.sort()` ro'yxatni yo'qotadi.
    - `b = a` nusxa emas. Nusxa: `a[:]`, `a.copy()`, `list(a)`.
    - `insert(-1, v)` elementni oxiriga emas, oxirgi elementdan **oldin** qo'yadi.
    - `[[0] * n] * m` hamma qatorlari bitta ro'yxat bo'lgan matritsa beradi.
    - `del x[i]` elementni, `del x` esa o'zgaruvchini o'chiradi.

## O'zingizni tekshiring

```quiz
? Bu kod nimani chiqaradi?
| x = [1, 2, 3, 4, 5]
| print(x[-4:-1])
+ `[2, 3, 4]`
- `[2, 3, 4, 5]`
- `[4, 3, 2]`
- `[1, 2, 3, 4]`
> −4 indeks — 2, −1 indeks — 5, lekin stop kirmaydi: [2, 3, 4].

? Bu kod nimani chiqaradi?
| x = [1, 2, 3]
| y = x
| y[0] = 9
| print(x)
- `[1, 2, 3]`
+ `[9, 2, 3]`
- `[9]`
- `[1, 2, 3, 9]`
> `y = x` nusxa olmaydi: ikkala nom bitta ro'yxatga qarab turadi.

? Bu kod nimani chiqaradi?
| x = [4, 2, 8]
| print(x.sort())
- `[2, 4, 8]`
+ `None`
- `[8, 4, 2]`
- `[4, 2, 8]`
> `sort()` ro'yxatni joyida saralaydi va `None` qaytaradi.

? Bu kod nimani chiqaradi?
| x = [0, 1, 2, 3]
| del x[::2]
| print(x)
- `[0, 2]`
+ `[1, 3]`
- `[]`
- `[2, 3]`
> `x[::2]` — 0- va 2-indekslar (0 va 2). Ular o'chiriladi, [1, 3] qoladi.

? Bu kod nimani chiqaradi?
| print([i * 2 for i in range(4) if i % 2])
- `[0, 4]`
+ `[2, 6]`
- `[0, 2, 4, 6]`
- `[1, 3]`
> `i % 2` faqat toq `i` lar uchun rost (1 va 3). Ular ikkiga ko'paytiriladi: [2, 6].

? Bu kod nimani chiqaradi?
| x = [[1, 2], [3, 4]]
| print(x[1][0] + x[-1][-1])
- `5`
+ `7`
- `6`
- `4`
> `x[1][0]` = 3, `x[-1][-1]` = 4. 3 + 4 = 7.
```
