---
title: Lug'atlar (dict)
section: 3.3
summary: Kalit va qiymat juftliklari, get() va KeyError, qo'shish va o'chirish, in, keys/values/items bilan tsikl va qanday qiymat kalit bo'la oladi
minutes: 14
---

Lug'at (dictionary) qiymatlarni raqam bo'yicha emas, **kalit** bo'yicha saqlaydi: xuddi so'z va uning tarjimasi kabi. Imtihonda lug'at savollari asosan uch narsani tekshiradi: yo'q kalitga murojaat qilsa nima bo'ladi, takroriy kalit bo'lsa nima bo'ladi va tsikl nimani aylanib chiqadi.

## Lug'at yaratish

Lug'at jingalak qavslarda `kalit: qiymat` juftliklaridan tuziladi. Kalitlar **takrorlanmaydi**, qiymatlar esa istalgancha takrorlanishi mumkin. `{}` bo'sh lug'at (bo'sh to'plam emas!).

```python
stock = {"apple": 3, "pear": 5}
print(stock["apple"], len(stock))
empty = {}
print(type(empty), len(empty))
```

```output
3 2
<class 'dict'> 0
```

`len()` lug'atdagi **juftliklar** sonini qaytaradi.

## Kalit bo'yicha o'qish: [] va get()

`d[kalit]` qiymatni qaytaradi. Kalit yo'q bo'lsa, `KeyError` chiqadi. `get()` metodi esa xato bermaydi: kalit topilmasa, `None` qaytaradi yoki ikkinchi argument sifatida berilgan standart qiymatni qaytaradi.

```python
stock = {"apple": 3, "pear": 5}
print(stock.get("plum"), stock.get("plum", 0))
print(stock["plum"])
```

```output
None 0
Traceback (most recent call last):
  File "<kod>", line 3, in <module>
    print(stock["plum"])
          ~~~~~^^^^^^^^
KeyError: 'plum'
```

## Qo'shish, o'zgartirish, o'chirish

- `d[k] = v` — kalit bo'lmasa **qo'shadi**, bo'lsa qiymatini **almashtiradi**.
- `del d[k]` — juftlikni o'chiradi (kalit yo'q bo'lsa `KeyError`).
- `d.pop(k)` — juftlikni o'chiradi va qiymatini qaytaradi.
- `d.update(boshqa)` — boshqa lug'atdagi juftliklarni qo'shadi yoki yangilaydi.
- `d.popitem()` — oxirgi qo'shilgan juftlikni olib tashlaydi, `d.clear()` — hammasini.

```python
stock = {"apple": 3}
stock["pear"] = 5
stock["apple"] = 10
del stock["pear"]
print(stock)
stock.update({"kiwi": 7, "apple": 1})
print(stock)
print(stock.pop("kiwi"), stock)
```

```output
{'apple': 10}
{'apple': 1, 'kiwi': 7}
7 {'apple': 1}
```

Lug'at literalida bir kalit ikki marta yozilsa, xato chiqmaydi: **oxirgi qiymat** qoladi, kalit esa birinchi o'rnida turadi.

```python
d = {"a": 1, "b": 2, "a": 3}
print(d, len(d))
```

```output
{'a': 3, 'b': 2} 2
```

## in operatori

`in` faqat **kalitlarni** tekshiradi. Qiymatni qidirish uchun `in d.values()` yoziladi:

```python
d = {"a": 1, "b": 2}
print("a" in d, 1 in d, 2 in d.values())
```

```output
True False True
```

## keys(), values(), items() va tsikl

Lug'at bo'ylab oddiy `for` **kalitlarni** beradi. `items()` esa `(kalit, qiymat)` juftliklarini beradi, ularni darhol ikki o'zgaruvchiga yoyish mumkin. Python 3.7 dan boshlab lug'at elementlarni **qo'shilgan tartibida** saqlaydi.

```python
prices = {"tea": 2, "cake": 5}
for key in prices:
    print(key, end=" ")
print()
for key, value in prices.items():
    print(key, "=", value)
print(list(prices.keys()), list(prices.values()))
```

```output
tea cake
tea = 2
cake = 5
['tea', 'cake'] [2, 5]
```

Kalitlarni alifbo tartibida aylanib chiqish uchun `sorted(d)` ishlatiladi:

```python
ages = {"Bob": 17, "Ann": 15, "Cid": 16}
for name in sorted(ages):
    print(name, ages[name])
```

```output
Ann 15
Bob 17
Cid 16
```

## Nima kalit bo'la oladi

Kalit **o'zgarmas** (hashable) qiymat bo'lishi kerak: son, satr, tuple. Ro'yxat yoki lug'at kalit bo'la olmaydi: bu `TypeError` beradi. Qiymat esa istalgan narsa bo'lishi mumkin.

```python
d = {(1, 2): "point", 10: "ten", 2.5: "float"}
print(d[(1, 2)], d[10], d[2.5])
```

```output
point ten float
```

Lug'at ham ro'yxat kabi o'zgaruvchan: `b = a` nusxa olmaydi, nusxa uchun `a.copy()` kerak.

```python
a = {"x": 1}
b = a
c = a.copy()
b["y"] = 2
print(a, c)
```

```output
{'x': 1, 'y': 2} {'x': 1}
```

## Qanday yechiladi?

Lug'at savolida har bir qatordan keyin lug'atning **holatini** yozib boring. Ayniqsa sanash naqshini (har bir element necha marta uchraydi) tanib olishni o'rganing:

```python
counts = {}
for ch in "banana":
    counts[ch] = counts.get(ch, 0) + 1
print(counts)
```

```output
{'b': 1, 'a': 3, 'n': 2}
```

| Harf | `counts.get(ch, 0)` | Lug'at keyin |
|---|---|---|
| b | 0 | `{'b': 1}` |
| a | 0 | `{'b': 1, 'a': 1}` |
| n | 0 | `{'b': 1, 'a': 1, 'n': 1}` |
| a | 1 | `{'b': 1, 'a': 2, 'n': 1}` |
| n | 1 | `{'b': 1, 'a': 2, 'n': 2}` |
| a | 2 | `{'b': 1, 'a': 3, 'n': 2}` |

Tekshirish ro'yxati: (1) murojaat `[]` bilanmi yoki `get()` bilanmi, (2) kalit bormi, (3) bir xil kalit qayta yozilmadimi, (4) tsikl nimani aylanyapti: kalitlarnimi, `values()` nimi yoki `items()` nimi.

## Tuzoqlar

!!! warning "Ko'p uchraydigan xatolar"
    - Yo'q kalit: `d[k]` → `KeyError`, `d.get(k)` → `None`.
    - `in` kalitni tekshiradi, qiymatni emas.
    - Takroriy kalit xato emas: oxirgi qiymat qoladi.
    - `for x in d` kalitlarni beradi. Juftliklar uchun `d.items()` kerak.
    - Ro'yxat kalit bo'la olmaydi, tuple bo'la oladi.
    - `{}` bo'sh lug'at.

## O'zingizni tekshiring

```quiz
? Bu kod nimani chiqaradi?
| d = {"a": 1, "b": 2, "a": 3}
| print(len(d), d["a"])
- `3 1`
+ `2 3`
- `3 3`
- `KeyError` xatosi
> Kalit takrorlanmaydi: "a" ning qiymati 3 ga almashadi. Lug'atda ikkita juftlik qoladi.

? Bu kod nimani chiqaradi?
| d = {1: "x", 2: "y"}
| print(d.get(3, "z"))
- `None`
+ `z`
- `KeyError` xatosi
- `3`
> 3 kaliti yo'q, shuning uchun `get()` ikkinchi argumentni qaytaradi.

? Bu kod nimani chiqaradi?
| d = {"k": 1}
| print(d["K"])
- `1`
- `None`
+ `KeyError` xatosi
- `NameError` xatosi
> Kalitlarda katta-kichik harf farq qiladi: "K" kaliti yo'q.

? Bu kod nimani chiqaradi?
| d = {"x": 10, "y": 20}
| print(10 in d, "y" in d)
- `True True`
+ `False True`
- `True False`
- `False False`
> `in` faqat kalitlarni tekshiradi. 10 — qiymat, kalit emas.

? Bu kod nimani chiqaradi?
| d = {}
| d[1] = "a"
| d[2] = "b"
| d[1] = "c"
| print(list(d.values()))
- `['a', 'b', 'c']`
+ `['c', 'b']`
- `['b', 'c']`
- `['a', 'b']`
> `d[1] = "c"` yangi juftlik qo'shmaydi, 1 kalitining qiymatini almashtiradi. Tartib o'zgarmaydi.

? Bu kod nimani chiqaradi?
| d = {"a": 1, "b": 2}
| s = ""
| for k, v in d.items():
|     s += k * v
| print(s)
+ `abb`
- `ab`
- `3`
- `a1b2`
> "a" * 1 = "a", "b" * 2 = "bb". Hammasi qo'shilib "abb" bo'ladi.
```
