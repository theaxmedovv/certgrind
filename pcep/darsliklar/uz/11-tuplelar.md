---
title: Tuple'lar: o'zgarmas ketma-ketlik
section: 3.2
summary: Tuple yaratish (va bitta elementli tuple tuzog'i), indekslash va kesish, o'zgarmaslik, unpacking va tuple bilan ro'yxat farqi
minutes: 10
---

Tuple ro'yxatga juda o'xshaydi: unda ham elementlar tartib bilan turadi, indekslash va kesish ham xuddi shunday. Asosiy farq bitta: tuple **o'zgarmas** (immutable). Yaratilgandan keyin uning elementlarini almashtirib, qo'shib yoki o'chirib bo'lmaydi.

## Tuple yaratish

Tuple odatda oddiy qavslarda yoziladi, lekin aslida tuple'ni **vergul** yaratadi, qavs emas. Shuning uchun:

- `(1, 2, 3)` va `4, 5` — tuple.
- `(6,)` — bitta elementli tuple. Vergul **shart**.
- `(7)` — tuple emas, oddiy `int`. Qavslar bu yerda shunchaki ifodani o'raydi.

```python
a = (1, 2, 3)
b = 4, 5
c = (6,)
d = (7)
print(type(a), type(b), type(c), type(d))
```

```output
<class 'tuple'> <class 'tuple'> <class 'tuple'> <class 'int'>
```

Bo'sh tuple `()` ko'rinishida yoziladi. `tuple()` funksiyasi esa ro'yxat yoki satrdan tuple yasaydi:

```python
empty = ()
print(len(empty), tuple([1, 2]), tuple("hi"))
```

```output
0 (1, 2) ('h', 'i')
```

## Indekslash va kesish

Bu yerda hammasi ro'yxatdagidek. Faqat kesish natijasi ham tuple bo'ladi:

```python
t = (10, 20, 30, 40)
print(t[0], t[-1], t[1:3], len(t))
```

```output
10 40 (20, 30) 4
```

## O'zgarmaslik

Tuple elementiga yangi qiymat berish yoki uni o'chirish `TypeError` beradi. `append`, `insert`, `remove`, `sort` kabi metodlar tuple'da umuman yo'q.

```python
t = (1, 2, 3)
t[0] = 100
```

```output
Traceback (most recent call last):
  File "<kod>", line 2, in <module>
    t[0] = 100
    ~^^^
TypeError: 'tuple' object does not support item assignment
```

```python
t = (1, 2, 3)
del t[0]
```

```output
Traceback (most recent call last):
  File "<kod>", line 2, in <module>
    del t[0]
        ~^^^
TypeError: 'tuple' object doesn't support item deletion
```

Lekin `+` va `*` bilan **yangi** tuple yaratib, uni o'sha nomga berish mumkin. Bu tuple'ni o'zgartirish emas, eski tuple shunchaki boshqasi bilan almashtiriladi. `del t` (butun tuple) ham ishlaydi:

```python
t = (1, 2, 3)
t = t + (4,)
print(t, t * 2)
```

```output
(1, 2, 3, 4) (1, 2, 3, 4, 1, 2, 3, 4)
```

**Muhim nozik joy:** tuple ichida ro'yxat bo'lsa, o'sha **ro'yxatni** o'zgartirish mumkin. Tuple faqat qaysi obyektlarni saqlashini «eslab qoladi», ularning ichini emas:

```python
t = (1, [2, 3])
t[1].append(4)
print(t)
```

```output
(1, [2, 3, 4])
```

## Metodlar va funksiyalar

Tuple'da faqat ikkita metod bor: `count()` va `index()`. `len()`, `min()`, `max()`, `sum()`, `sorted()` va `in` ham ishlaydi. `sorted()` esa **ro'yxat** qaytaradi:

```python
t = (3, 1, 3, 2)
print(t.count(3), t.index(2), 2 in t, sorted(t))
```

```output
2 3 True [1, 2, 3, 3]
```

## Unpacking (yoyish)

Tuple elementlarini bir nechta o'zgaruvchiga birdaniga berish mumkin. O'zgaruvchilar soni elementlar soniga **teng** bo'lishi kerak, aks holda `ValueError` chiqadi. Ikki o'zgaruvchining qiymatini almashtirish ham shu usulda ishlaydi:

```python
point = (3, 4)
x, y = point
print(x + y)
a, b = 1, 2
a, b = b, a
print(a, b)
```

```output
7
2 1
```

Tuple'lar ro'yxati bo'ylab aylanganda ham har bir tuple'ni darhol yoyish mumkin:

```python
pairs = [(1, "a"), (2, "b")]
for number, letter in pairs:
    print(number, letter)
```

```output
1 a
2 b
```

## Tuple va ro'yxat

| | Ro'yxat (list) | Tuple |
|---|---|---|
| Yozilishi | `[1, 2]` | `(1, 2)` yoki `1, 2` |
| O'zgartirish mumkinmi | ha (mutable) | yo'q (immutable) |
| Metodlar | ko'p: `append`, `sort`, `pop` … | faqat `count`, `index` |
| Indekslash, kesish, `in`, `len` | bor | bor |
| Lug'at kaliti bo'la oladimi | yo'q | ha |
| Qachon ishlatiladi | ma'lumot o'zgarib turganda | ma'lumot o'zgarmasligi kerak bo'lganda |

## Qanday yechiladi?

Tuple bilan bog'liq savolda uchta savolni bering:

1. **Bu haqiqatan tuple'mi?** Vergulni qidiring: `(5)` int, `(5,)` tuple.
2. **Kod tuple'ning o'zini o'zgartirishga urinyaptimi?** (`t[i] = …`, `del t[i]`, `t.append`) Ha bo'lsa, javob xato (`TypeError` yoki `AttributeError`).
3. **Yangi tuple yaratilyaptimi?** `+`, `*` va kesish har doim yangi tuple beradi.

```python
t = (1, 2) * 2 + (3,)
print(t, len(t), t[::-2])
```

```output
(1, 2, 1, 2, 3) 5 (3, 1, 1)
```

`(1, 2) * 2` → `(1, 2, 1, 2)`, keyin `+ (3,)` → `(1, 2, 1, 2, 3)`. `t[::-2]` oxiridan har ikkinchi element: 4-, 2- va 0-indekslar → `(3, 1, 1)`.

## Tuzoqlar

!!! warning "Ko'p uchraydigan xatolar"
    - `(5)` tuple emas, `int`. Bitta elementli tuple: `(5,)`.
    - `t[0] = …` va `del t[0]` `TypeError` beradi.
    - Tuple ichidagi ro'yxatni o'zgartirish **mumkin**.
    - `tuple("abc")` → `('a', 'b', 'c')`.
    - `sorted(t)` tuple emas, ro'yxat qaytaradi.
    - Unpacking'da o'zgaruvchilar soni elementlar soniga teng bo'lmasa, `ValueError` chiqadi.

## O'zingizni tekshiring

```quiz
? Bu kod nimani chiqaradi?
| t = (1,) * 3
| print(t)
- `(3,)`
+ `(1, 1, 1)`
- `[1, 1, 1]`
- `3`
> `(1,)` bitta elementli tuple. `* 3` uni uch marta takrorlaydi.

? Bu kod nimani chiqaradi?
| t = (5)
| print(type(t))
- `<class 'tuple'>`
+ `<class 'int'>`
- `<class 'list'>`
- `5`
> Vergul yo'q, shuning uchun bu shunchaki qavsdagi son.

? Bu kod nimani chiqaradi?
| t = (1, 2, 3)
| t[1] = 5
| print(t)
- `(1, 5, 3)`
+ `TypeError` xatosi
- `(1, 2, 3)`
- `ValueError` xatosi
> Tuple o'zgarmas: elementga yangi qiymat berib bo'lmaydi.

? Bu kod nimani chiqaradi?
| t = ([1], 2)
| t[0].append(3)
| print(t)
- `([1], 2)`
+ `([1, 3], 2)`
- `TypeError` xatosi
- `([1], 2, 3)`
> Tuple o'zgarmadi, u hamon o'sha ro'yxatni saqlaydi. Lekin ro'yxatning o'zi o'zgaruvchan.

? Bu kod nimani chiqaradi?
| a, b, c = (1, 2, 3)[::-1]
| print(a)
- `1`
+ `3`
- `(3, 2, 1)`
- `ValueError` xatosi
> `(1, 2, 3)[::-1]` → `(3, 2, 1)`. Yoyilganda `a` = 3.

? Bu kod nimani chiqaradi?
| print(tuple("hi") + (1,))
- `('hi', 1)`
+ `('h', 'i', 1)`
- `('h', 'i', (1,))`
- `TypeError` xatosi
> `tuple("hi")` satrni harflarga ajratadi: ('h', 'i'). Keyin unga (1,) qo'shiladi.
```
