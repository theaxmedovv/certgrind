---
title: Taqqoslash, mantiqiy va bitli operatorlar
section: 1.4
summary: == != < > operatorlari, and, or, not va ularning qisqa tutashuvi, & | ^ ~ << >> bitli operatorlar va to'liq ustuvorlik jadvali
minutes: 15
---

Bu darslikda shartlar va hisob-kitoblarda ishlatiladigan qolgan operatorlarni ko'rib chiqamiz. Oxirida barcha operatorlarning to'liq ustuvorlik jadvali bor: imtihonda «aralash» ifodalarni hisoblashda aynan u kerak bo'ladi.

## Taqqoslash operatorlari

| Operator | Ma'nosi | Misol | Natija |
|---|---|---|---|
| `==` | teng | `3 == 3.0` | `True` |
| `!=` | teng emas | `3 != 4` | `True` |
| `<`, `>` | kichik, katta | `2 > 5` | `False` |
| `<=`, `>=` | kichik yoki teng, katta yoki teng | `5 >= 5` | `True` |

Taqqoslash natijasi doim `True` yoki `False`. `=` (qiymat berish) bilan `==` (taqqoslash) ni adashtirmang.

- int bilan float qiymati bo'yicha solishtiriladi: `1 == 1.0` → `True`.
- Satr va son **hech qachon teng emas**, lekin bu xato ham emas: `"5" == 5` → `False`.
- Satrlar belgilarning kodi bo'yicha, harfma-harf solishtiriladi. Katta harflar kichik harflardan «oldin» keladi (`"Z" < "a"`). `"10" < "9"` esa `True`, chunki birinchi belgilar solishtiriladi: `"1"` < `"9"`.

```python
print(1 == 1.0, "5" == 5, 3 != 3.0)
print("apple" < "banana", "Zoo" < "apple", "10" < "9")
```

```output
True False False
True True True
```

Satr bilan sonni `<` yoki `>` bilan solishtirib bo'lmaydi: bu `TypeError`.

```python
print("5" < 5)
```

```output
Traceback (most recent call last):
  File "<kod>", line 1, in <module>
    print("5" < 5)
          ^^^^^^^
TypeError: '<' not supported between instances of 'str' and 'int'
```

Python'da taqqoslashlarni zanjir qilib yozish mumkin: `1 < x < 10` bu `1 < x and x < 10` degani.

```python
x = 5
print(1 < x < 10, 10 < x < 20)
```

```output
True False
```

## Mantiqiy operatorlar: not, and, or

| A | B | `A and B` | `A or B` |
|---|---|---|---|
| `True` | `True` | `True` | `True` |
| `True` | `False` | `False` | `True` |
| `False` | `True` | `False` | `True` |
| `False` | `False` | `False` | `False` |

`not` qiymatni teskarisiga o'zgartiradi. Ular orasidagi ustuvorlik: **`not` → `and` → `or`**. Barcha taqqoslashlar esa ulardan **oldin** bajariladi:

```python
print(not True, True and False, True or False)
print(not 1 == 2, True or False and False)
```

```output
False False True
True True
```

`not 1 == 2` → `not (1 == 2)` → `not False` → `True`. `True or False and False` → `True or (False and False)` → `True`.

## Rost va yolg'on qiymatlar (truthy/falsy)

Shart sifatida istalgan qiymatni ishlatish mumkin. Quyidagilar **yolg'on** (falsy) hisoblanadi: `False`, `None`, `0`, `0.0`, bo'sh satr `""`, bo'sh ro'yxat `[]`, bo'sh tuple `()`, bo'sh lug'at `{}`. Qolgan hamma narsa **rost** (truthy), jumladan `" "` (bo'sh joyli satr), `"False"` va `[0]`.

```python
print(bool(0), bool(0.0), bool(""), bool(None), bool([]))
print(bool(7), bool(" "), bool("False"), bool([0]))
```

```output
False False False False False
True True True True
```

## and va or operandni qaytaradi

Ko'pchilik bilmaydigan muhim qoida: `and` va `or` har doim ham `True`/`False` qaytarmaydi, ular **operandlardan birini** qaytaradi:

- `A or B`: agar `A` rost bo'lsa, `A` ni qaytaradi, aks holda `B` ni.
- `A and B`: agar `A` yolg'on bo'lsa, `A` ni qaytaradi, aks holda `B` ni.

```python
print(0 or 5, 3 and 4, 0 and 7, None or "default")
```

```output
5 4 0 default
```

Bu **qisqa tutashuv** (short-circuit) deb ataladi: natija aniq bo'lishi bilan ikkinchi qism umuman hisoblanmaydi. Shuning uchun quyidagi kodda nolga bo'lish xatosi chiqmaydi:

```python
x = 0
print(x != 0 and 10 / x > 1)
print(x == 0 or 10 / x > 1)
```

```output
False
True
```

## Bitli operatorlar

Bitli operatorlar butun sonning **ikkilik ko'rinishidagi har bir bit** ustida ishlaydi:

| Operator | Nomi | Qoida |
|---|---|---|
| `&` | bitli VA (AND) | ikkala bit 1 bo'lsa → 1 |
| `|` | bitli YOKI (OR) | kamida bittasi 1 bo'lsa → 1 |
| `^` | istisno qiluvchi YOKI (XOR) | bitlar har xil bo'lsa → 1 |
| `~` | bitli EMAS (NOT) | `~x` = `-x - 1` |
| `<<` | chapga surish | `x << n` = `x * 2**n` |
| `>>` | o'ngga surish | `x >> n` = `x // 2**n` |

```python
a = 12  # 0b1100
b = 10  # 0b1010
print(a & b, a | b, a ^ b)
print(~a, a << 2, a >> 2)
```

```output
8 14 6
-13 48 3
```

Bitlarni ustun qilib yozsangiz, hisoblash oson bo'ladi:

```text
  1100  (12)      1100  (12)      1100  (12)
& 1010  (10)    | 1010  (10)    ^ 1010  (10)
  ----            ----            ----
  1000  (8)       1110  (14)      0110  (6)
```

`and` bilan `&` ni adashtirmang: `and` mantiqiy operator va operandni qaytaradi, `&` esa bitlar ustida ishlaydi.

```python
print(4 and 2, 4 & 2, 4 or 2, 4 | 2)
```

```output
2 0 4 6
```

## To'liq ustuvorlik jadvali

| № | Operatorlar | Turi |
|---|---|---|
| 1 | `**` | daraja |
| 2 | `+x`, `-x`, `~x` | unar |
| 3 | `*`, `/`, `//`, `%` | ko'paytirish va bo'lish |
| 4 | `+`, `-` | qo'shish va ayirish |
| 5 | `<<`, `>>` | surish |
| 6 | `&` | bitli VA |
| 7 | `^` | bitli XOR |
| 8 | `|` | bitli YOKI |
| 9 | `==`, `!=`, `<`, `<=`, `>`, `>=`, `in`, `is` | taqqoslash |
| 10 | `not` | mantiqiy EMAS |
| 11 | `and` | mantiqiy VA |
| 12 | `or` | mantiqiy YOKI |

```python
print(1 + 2 << 1, 6 & 3 | 8, not 0 + 1)
```

```output
6 10 False
```

`1 + 2` avval (3), keyin `3 << 1` = 6. `6 & 3` = 2, keyin `2 | 8` = 10. `not 0 + 1` = `not (0 + 1)` = `not 1` = `False`.

## Qanday yechiladi?

Aralash mantiqiy ifodani **ustuvorlik qatlamlari** bo'yicha hisoblang: avval arifmetika, keyin taqqoslash, keyin `not`, `and` va oxirida `or`.

```python
print(not 0 or 3 > 4 and 1)
```

```output
True
```

1. Taqqoslash: `3 > 4` → `False`. Ifoda: `not 0 or False and 1`.
2. `not`: `not 0` → `True`. Ifoda: `True or False and 1`.
3. `and`: `False and 1` → `False` (birinchi operand yolg'on, uni qaytaradi). Ifoda: `True or False`.
4. `or`: `True`.

**Bitli savollarda** sonlarni ikkilikka o'giring, ustun qilib yozing va har bir ustunni alohida hisoblang. `~x` uchun formulani eslang: `-x - 1`.

## Tuzoqlar

!!! warning "Ko'p uchraydigan xatolar"
    - `and`/`or` operandni qaytaradi: `0 or 5` → `5`, `3 and 4` → `4`.
    - Hamma operand yolg'on bo'lsa, `or` **oxirgisini** qaytaradi: `0 or "" or None` → `None`.
    - `"10" < "9"` → `True`: satrlar belgima-belgi solishtiriladi.
    - `"5" == 5` → `False` (xato emas), `"5" < 5` esa `TypeError`.
    - `~5` → `-6`, `5` emas va `-5` ham emas.
    - `4 and 2` → `2`, lekin `4 & 2` → `0`.
    - `not` taqqoslashdan keyin bajariladi: `not 1 == 2` → `True`.

## O'zingizni tekshiring

```quiz
? Bu kod nimani chiqaradi?
| print(5 > 3 and 2 > 4 or not False)
+ `True`
- `False`
- `None`
- `TypeError` xatosi
> `5 > 3` → True, `2 > 4` → False. `True and False` → False, `not False` → True. `False or True` → True.

? Bu kod nimani chiqaradi?
| print(0 or "" or None)
- `0`
- `False`
+ `None`
- `True`
> Hamma operand yolg'on, shuning uchun `or` oxirgi operandni qaytaradi: `None`.

? Bu kod nimani chiqaradi?
| print(9 & 5, 9 | 5)
+ `1 13`
- `13 1`
- `14 4`
- `True True`
> 9 = 1001, 5 = 0101. `&` → 0001 = 1, `|` → 1101 = 13.

? Bu kod nimani chiqaradi?
| print(~5)
- `-5`
+ `-6`
- `10`
- `2`
> `~x` = −x − 1, shuning uchun `~5` = −6.

? Bu kod nimani chiqaradi?
| print(1 << 3 >> 1)
+ `4`
- `16`
- `2`
- `8`
> `<<` va `>>` bir xil darajada, chapdan o'ngga: `1 << 3` = 8, `8 >> 1` = 4.

? Bu kod nimani chiqaradi?
| print("abc" < "abd", "B" > "a")
+ `True False`
- `True True`
- `False False`
- `False True`
> "abc" va "abd" uchinchi belgida farq qiladi: "c" < "d". Katta harf "B" (66) kichik harf "a" (97) dan kichik.
```
