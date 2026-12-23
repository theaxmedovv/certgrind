---
title: print() va input(): kiritish va chiqarish
section: 1.5
summary: print() ning sep va end parametrlari, maxsus belgilar, input() har doim satr qaytarishi va int()/float() bilan o'girish
minutes: 10
---

Deyarli har bir imtihon savoli `print()` bilan tugaydi. Shuning uchun u qanday ishlashini, ayniqsa `sep` va `end` parametrlarini aniq bilish kerak. `input()` haqidagi savollarning asosiy tuzog'i esa bitta: u **har doim satr qaytaradi**.

## print() qanday ishlaydi

`print()` ga istalgancha qiymat berish mumkin. U ularni **bo'sh joy** bilan ajratib chiqaradi va oxirida **yangi qatorga** o'tadi. Argumentsiz `print()` bo'sh qator chiqaradi.

```python
print("a", 1, 2.5, True)
print()
print("end")
```

```output
a 1 2.5 True

end
```

## sep va end parametrlari

`print()` ning ikkita muhim kalit so'zli (keyword) parametri bor:

- `sep` — qiymatlar orasiga qo'yiladigan satr. Standart qiymati: `" "` (bo'sh joy).
- `end` — oxiriga qo'yiladigan satr. Standart qiymati: `"\n"` (yangi qator).

```python
print(1, 2, 3, sep="-")
print("a", "b", sep="")
print("x", end="")
print("y", end="!\n")
print("A", "B", sep="*", end=".\n")
```

```output
1-2-3
ab
xy!
A*B.
```

`print("x", end="")` yangi qatorga o'tmadi, shuning uchun keyingi `print` davomidan yozdi: `xy!`.

`sep` faqat qiymatlar **orasiga** qo'yiladi. Qiymat bitta bo'lsa, `sep` hech narsa qilmaydi:

```python
print("one", sep="-")
print("two", end=" ")
print("three")
```

```output
one
two three
```

Kalit so'zli argumentlar oddiy argumentlardan **keyin** yoziladi: `print(sep="-", 1, 2)` — sintaksis xatosi.

## Maxsus belgilar (escape)

Satr ichidagi `\` belgisi keyingi belgi bilan birga maxsus ma'no beradi: `\n` yangi qator, `\t` tabulyatsiya, `\\` esa bitta teskari chiziq.

```python
print("line1\nline2")
print("C:\\folder")
```

```output
line1
line2
C:\folder
```

`print()` funksiyasi ekranga yozadi, lekin hech narsa **qaytarmaydi**, ya'ni `None` qaytaradi:

```python
result = print("hi")
print(result)
```

```output
hi
None
```

## input() — foydalanuvchidan qiymat olish

`input()` dastur ishini to'xtatadi, foydalanuvchi biror narsa yozib Enter bosishini kutadi va yozilganini **satr (str) sifatida** qaytaradi. Qavs ichiga yozilgan matn (prompt) oldin ekranga chiqadi.

Quyidagi misolda foydalanuvchi `Ali` va `15` ni kiritadi. Natijadagi birinchi ikki qator — prompt va foydalanuvchi yozgan qiymat:

```python
name = input("Name: ")
age = int(input("Age: "))
print(name, "will be", age + 1)
```

```stdin
Ali
15
```

```output
Name: Ali
Age: 15
Ali will be 16
```

Son kerak bo'lsa, natijani `int()` yoki `float()` bilan o'girish **shart**. Aks holda «son» bilan amal bajarganda kutilmagan natija chiqadi:

```python
x = input("Number: ")
print(x * 2)
print(int(x) * 2)
print(type(x))
```

```stdin
5
```

```output
Number: 5
55
10
<class 'str'>
```

`x * 2` satrni takrorladi (`"55"`), `int(x) * 2` esa haqiqiy ko'paytirish bajardi.

Foydalanuvchi kasr son kiritsa, `int()` uni o'gira olmaydi. Bunday holda `float()` kerak:

```python
n = int(input("Integer: "))
```

```stdin
2.5
```

```output
Integer: 2.5
Traceback (most recent call last):
  File "<kod>", line 1, in <module>
    n = int(input("Integer: "))
ValueError: invalid literal for int() with base 10: '2.5'
```

```python
n = float(input("Number: "))
print(n * 2)
```

```stdin
2.5
```

```output
Number: 2.5
5.0
```

## Qanday yechiladi?

`print` savollarida har bir chaqiruv nima yozishini **belgima-belgi** yozib chiqing: qiymatlar, ular orasidagi `sep`, oxiridagi `end`. Keyin hammasini ketma-ket qo'shing va qayerda `\n` borligiga qarang.

```python
print("A", "B", sep="", end="-")
print("C", "D", sep="+")
print("E", end="")
```

```output
AB-C+D
E
```

1. Birinchi `print`: `A` + `""` + `B` + `"-"` → `AB-` (yangi qator yo'q).
2. Ikkinchi `print`: `C` + `"+"` + `D` + `"\n"` → `C+D` va yangi qator. Hozircha: `AB-C+D`.
3. Uchinchi `print`: `E` (oxirida hech narsa yo'q). Natija ikki qator: `AB-C+D` va `E`.

`input` savollarida esa birinchi savol: **qiymat qachon va qanday o'giriladi?** O'girilmagan `input()` natijasi satr. Satr bilan `+` qo'shib yozadi, `*` esa takrorlaydi.

## Tuzoqlar

!!! warning "Ko'p uchraydigan xatolar"
    - `input()` doim **str** qaytaradi, foydalanuvchi son kiritsa ham.
    - Qiymat bitta bo'lsa, `sep` hech narsa qilmaydi.
    - `end=""` dan keyingi `print` o'sha qatorni davom ettiradi.
    - `int("2.5")` → `ValueError`. `float("5")` esa `5.0`.
    - `print()` ning o'zi `None` qaytaradi.
    - Kalit so'zli argument (`sep=`, `end=`) oddiy argumentlardan keyin yozilishi kerak.

## O'zingizni tekshiring

```quiz
? Bu kod nimani chiqaradi?
| print("a", "b", sep="+", end="=")
| print("c")
+ `a+b=c`
- `a b=c`
- `a+b+c`
- `ab=c`
> `a` va `b` orasiga `+`, oxiriga `=` qo'yiladi va yangi qator bo'lmaydi. Keyin `c` shu qatorda davom etadi.

? Bu kod nimani chiqaradi?
| print(1, 2, sep="", end="")
| print(3)
- `1 2 3`
- `1 23`
+ `123`
- `12`
> Birinchi `print` ajratuvchisiz va yangi qatorsiz `12` yozadi, ikkinchisi davomidan `3` ni qo'shadi.

? Foydalanuvchi `4` ni kiritdi. Ekranga nima chiqadi?
| x = input()
| print(x + x)
+ `44`
- `8`
- `4 4`
- `TypeError` xatosi
> `input()` satr qaytaradi: "4" + "4" = "44".

? `input()` funksiyasi qanday turdagi qiymat qaytaradi?
+ Har doim `str`
- Har doim `int`
- Kiritilganiga qarab `int` yoki `str`
- `float`
> Foydalanuvchi nima kiritmasin, `input()` satr qaytaradi. Son kerak bo'lsa, `int()` yoki `float()` bilan o'giriladi.

? Bu kod nimani chiqaradi?
| print("Hi", end=" ")
| print("there", sep="!")
+ `Hi there`
- `Hi!there`
- `Hi there!`
- `Hi!`
> `end=" "` qatorni bo'sh joy bilan tugatadi. Ikkinchi `print` da qiymat bitta, shuning uchun `sep` ishlamaydi.

? Foydalanuvchi `2.5` ni kiritsa, nima bo'ladi?
| n = int(input())
+ `ValueError` xatosi
- `n` ga `2` yoziladi
- `n` ga `2.5` yoziladi
- `n` ga `3` yoziladi
> `int()` nuqtali satrni o'gira olmaydi. `int(2.5)` (son) 2 bo'lardi, lekin bu yerda `int("2.5")` (satr).
```
