---
title: if, elif va else: qaror qabul qilish
section: 2.1
summary: Shartli operatorlar, elif zanjiri va alohida if'lar farqi, ichma-ich shartlar, rost/yolg'on qiymatlar va pass
minutes: 12
---

Dastur har doim ham bir xil ishlamaydi: ba'zan «agar … bo'lsa, … qil» deyish kerak. Buning uchun `if` ishlatiladi. 2-modul imtihonning eng katta qismi (29%), va uning yarmiga yaqini shartlar bilan bog'liq.

## if

`if` dan keyin **shart** va ikki nuqta yoziladi. Shart rost bo'lsa, chekinish bilan yozilgan blok bajariladi, yolg'on bo'lsa tashlab ketiladi:

```python
temperature = 30
if temperature > 25:
    print("hot")
print("checked")
```

```output
hot
checked
```

`print("checked")` chekinishsiz yozilgan, shuning uchun u shartga bog'liq emas va har doim bajariladi.

## if–else

Shart yolg'on bo'lganda boshqa ish qilish kerak bo'lsa, `else` qo'shiladi. `else` da shart yozilmaydi:

```python
n = 7
if n % 2 == 0:
    print(n, "is even")
else:
    print(n, "is odd")
```

```output
7 is odd
```

## if–elif–else zanjiri

Ikkitadan ko'p variant bo'lsa, `elif` («else if») ishlatiladi. Shartlar **yuqoridan pastga** tekshiriladi va **birinchi rost** chiqqan shartning bloki bajariladi. Qolganlari hatto tekshirilmaydi ham. `else` ixtiyoriy: hech bir shart rost bo'lmasa, u bajariladi.

```python
score = 85
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
else:
    print("F")
```

```output
B
```

85 ≥ 70 ham rost, lekin `score >= 80` undan oldin rost chiqdi, shuning uchun faqat `B` chiqdi. Demak **tartib muhim**. Shartlarni noto'g'ri tartibda yozsangiz, natija buziladi:

```python
score = 85
if score >= 70:
    print("C")
elif score >= 80:
    print("B")
```

```output
C
```

## Alohida if'lar va elif farqi

Bir nechta alohida `if` lar **har biri mustaqil** tekshiriladi, shuning uchun bir nechta blok bajarilishi mumkin. `elif` zanjirida esa ko'pi bilan bittasi bajariladi.

```python
x = 15
if x > 5:
    print("more than 5")
if x > 10:
    print("more than 10")
if x > 20:
    print("more than 20")
```

```output
more than 5
more than 10
```

Shu kodda `if` larni `elif` ga almashtirsangiz, faqat `more than 5` chiqadi.

## Ichma-ich shartlar

`if` ichida boshqa `if` bo'lishi mumkin. Qaysi `else` qaysi `if` ga tegishli ekanini **chekinish** belgilaydi: `else` o'zi bilan bir xil chekinishdagi `if` ga tegishli.

```python
x, y = 4, -2
if x > 0:
    if y > 0:
        print("both positive")
    else:
        print("only x positive")
else:
    print("x is not positive")
```

```output
only x positive
```

## Shart sifatida istalgan qiymat

Shart `True`/`False` bo'lishi shart emas. Python qiymatning rost yoki yolg'onligiga qaraydi: `0`, `0.0`, `""`, `None`, bo'sh ro'yxat yolg'on, qolgani rost.

```python
name = ""
if name:
    print("Hello,", name)
else:
    print("name is empty")
if "0":
    print("'0' is truthy")
```

```output
name is empty
'0' is truthy
```

## Shartli ifoda va pass

Ikki variantdan birini tanlab, qiymatga berish uchun qisqa yozuv bor: `A if shart else B`.

```python
age = 15
status = "adult" if age >= 18 else "minor"
print(status)
```

```output
minor
```

Python'da blok bo'sh bo'lishi mumkin emas. Hozircha hech narsa qilmaslik kerak bo'lsa, `pass` yoziladi. U hech narsa qilmaydi, faqat bo'sh joyni egallaydi:

```python
x = 3
if x > 0:
    pass
else:
    print("not positive")
print("finished")
```

```output
finished
```

## Qanday yechiladi?

1. Avval kod tuzilishini aniqlang: bu bitta `if–elif–else` zanjirimi yoki bir nechta **alohida** `if`mi? Buni chekinish va `elif` so'zi ko'rsatadi.
2. Zanjirda shartlarni yuqoridan tekshiring va **birinchi rost** shartda to'xtang.
3. Alohida `if` larda o'zgaruvchi qiymati oldingi blokda **o'zgargan bo'lishi** mumkin: keyingi shartni yangi qiymat bilan tekshiring.

```python
x = 1
if x == 1:
    x = 2
if x == 2:
    x = 3
else:
    x = 4
print(x)
```

```output
3
```

Birinchi `if` da `x` 2 bo'ldi. Ikkinchi `if` alohida, u yangi qiymatni tekshiradi: `x == 2` rost, demak `x = 3`. `else` bu ikkinchi `if` ga tegishli, shuning uchun u bajarilmaydi.

Yana bir mashhur tuzoq — «yoki» shartini noto'g'ri yozish:

```python
x = 5
if x == 1 or 2:
    print("yes")
else:
    print("no")
```

```output
yes
```

`x == 1 or 2` bu `(x == 1) or 2` degani: `False or 2` → `2`, bu esa rost qiymat. To'g'ri yozuv: `x == 1 or x == 2`.

## Tuzoqlar

!!! warning "Ko'p uchraydigan xatolar"
    - Shartda `=` emas, `==` yoziladi: `if x = 5:` sintaksis xatosi.
    - `elif` zanjirida faqat **birinchi** rost shart bajariladi. Shartlar tartibi muhim.
    - Alohida `if` larning har biri tekshiriladi, ulardan bir nechtasi bajarilishi mumkin.
    - `else` chekinishi bir xil bo'lgan eng yaqin `if` ga tegishli.
    - `if x == 1 or 2:` har doim rost.
    - Bo'sh blok uchun `pass` kerak, aks holda `IndentationError` chiqadi.

## O'zingizni tekshiring

```quiz
? Bu kod nimani chiqaradi?
| a = 7
| if a > 5:
|     a -= 5
| elif a > 1:
|     a -= 1
| print(a)
- `1`
+ `2`
- `6`
- `7`
> `a > 5` rost, `a` 2 bo'ladi. Bu zanjir, shuning uchun `elif` tekshirilmaydi.

? Bu kod nimani chiqaradi?
| a = 7
| if a > 5:
|     a -= 5
| if a > 1:
|     a -= 1
| print(a)
+ `1`
- `2`
- `6`
- `0`
> Bu ikki alohida `if`. Birinchisidan keyin `a` = 2, ikkinchisi `2 > 1` ni tekshiradi va `a` 1 bo'ladi.

? Bu kod nimani chiqaradi?
| x = 0
| if x:
|     print("A")
| elif x == 0.0:
|     print("B")
| else:
|     print("C")
- `A`
+ `B`
- `C`
- `A` va `B`
> `0` yolg'on qiymat, shuning uchun `if x:` bajarilmaydi. `0 == 0.0` esa rost.

? Bu kod nimani chiqaradi?
| x = 3
| if x == 1 or 5:
|     print("one")
| else:
|     print("other")
+ `one`
- `other`
- `TypeError` xatosi
- `one` va `other`
> `(x == 1) or 5` → `False or 5` → `5`, bu rost qiymat.

? Bu kod nimani chiqaradi?
| n = -4
| if n > 0:
|     if n % 2 == 0:
|         print("even positive")
| else:
|     print("not positive")
- `even positive`
+ `not positive`
- Hech narsa chiqmaydi
- `even positive` va `not positive`
> `else` tashqi `if` bilan bir xil chekinishda, demak unga tegishli. `n > 0` yolg'on, shuning uchun `else` bajariladi.

? Hech narsa qilmaydigan va bo'sh blok o'rniga yoziladigan ko'rsatma qaysi?
+ `pass`
- `continue`
- `break`
- `None`
> `pass` hech narsa qilmaydi. `continue` va `break` tsikllar uchun, `None` esa qiymat.
```
