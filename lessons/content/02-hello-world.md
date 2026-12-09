---
title: Hello, World!
part: ilk-qadamlar
summary: Birinchi dastur, print() funksiyasi, matn va qo'shtirnoqlar, izohlar va kod qanday tartibda bajarilishi
minutes: 12
---

Dasturchilar orasida qadimiy an'ana bor: yangi tilni o'rganishni ekranga **Hello, World!** («Salom, dunyo!») yozadigan dasturdan boshlash. Biz ham shundan boshlaymiz.

## Birinchi dastur

```python
print("Hello, World!")
```

```output
Hello, World!
```

Bu bitta qatorda uchta muhim narsa bor:

- `print` — **funksiya**, ya'ni Python'ning tayyor buyrug'i. U qavs ichidagi narsani ekranga chiqaradi.
- `( )` — qavslar ichiga funksiyaga beriladigan ma'lumot yoziladi. Bu ma'lumot **argument** deyiladi.
- `"Hello, World!"` — qo'shtirnoq ichidagi matn. Python'da matn **string** (satr) deb ataladi.

!!! tip "Sinab ko'ring"
    Yuqoridagi koddagi matnni o'zgartiring — masalan, `"Salom, dunyo!"` deb yozing — va **Ishga tushirish** tugmasini bosing. Klaviaturada `Ctrl + Enter` ham ishlaydi.

## Qo'shtirnoqlar

Matnni qo'shaloq (`"..."`) yoki yakka (`'...'`) qo'shtirnoq ichiga olish mumkin — Python uchun farqi yo'q. Muhimi, matn qaysi qo'shtirnoq bilan boshlansa, o'sha bilan tugashi kerak.

```python
print("Salom!")
print('Salom!')
print("O'zbekiston")
print('Ustoz: "Barakalla!" dedi.')
```

```output
Salom!
Salom!
O'zbekiston
Ustoz: "Barakalla!" dedi.
```

O'zbekcha so'zlarda tutuq belgisi (`'`) ko'p uchraydi: *o'quvchi*, *g'alaba*, *ma'lumot*. Bunday matnlarni **qo'shaloq** qo'shtirnoqqa oling. Aks holda Python matn qayerda tugashini adashtiradi:

```python
print('O'zbekiston')
```

```output
  File "<kod>", line 1
    print('O'zbekiston')
                      ^
SyntaxError: unterminated string literal (detected at line 1)
```

`SyntaxError` — **sintaksis xatosi**: kod Python qoidalariga mos yozilmagan. Bu yerda Python `'O'` ni bitta matn deb tushundi, qolgan `zbekiston')` esa uning uchun ma'nosiz bo'lib qoldi.

## Bir nechta print

Dastur bir nechta qatordan iborat bo'lsa, Python ularni **yuqoridan pastga, navbat bilan** bajaradi. Har bir `print()` natijani yangi qatordan chiqaradi, bo'sh `print()` esa bo'sh qator qoldiradi.

```python
print("Mening birinchi dasturim")
print()
print("1-qadam: Python'ni o'rnatdim")
print("2-qadam: Hello, World! yozdim")
```

```output
Mening birinchi dasturim

1-qadam: Python'ni o'rnatdim
2-qadam: Hello, World! yozdim
```

## Sonlarni chiqarish

`print()` sonlarni ham chiqaradi. Sonlar qo'shtirnoqsiz yoziladi, shunda Python ular bilan hisoblay oladi. Farqiga e'tibor bering:

```python
print(2026)
print(7 + 3)
print("7 + 3")
```

```output
2026
10
7 + 3
```

Qo'shtirnoqsiz `7 + 3` — hisob-kitob, natijasi `10`. Qo'shtirnoq ichidagi `"7 + 3"` esa oddiy matn, Python uni o'zgartirmasdan chiqaradi.

Bir nechta qiymatni vergul bilan ajratib yozsangiz, `print()` ularni bitta qatorga, orasiga bo'sh joy qo'yib chiqaradi:

```python
print("Men", 13, "yoshdaman")
```

```output
Men 13 yoshdaman
```

## Izohlar

`#` belgisidan qator oxirigacha bo'lgan matn — **izoh** (comment). Python izohlarni butunlay e'tiborsiz qoldiradi. Ular odamlar uchun: kod nima qilishini tushuntirish yoki biror qatorni vaqtincha «o'chirib» qo'yish uchun yoziladi.

```python
# Bu dastur o'quvchini tabriklaydi
print("Tabriklaymiz!")  # qator oxiridagi izoh
# print("Bu qator bajarilmaydi")
```

```output
Tabriklaymiz!
```

!!! note "Yaxshi izoh qanday bo'ladi?"
    Izoh kod **nima uchun** yozilganini tushuntirsin. `print("Salom")  # salom chiqaradi` kabi izoh foydasiz — buni koddan ham ko'rish mumkin.

## Xato bo'lsa nima bo'ladi?

Python kodni qatorma-qator bajaradi va xatoga duch kelgan joyda **to'xtaydi**. Xatodan oldingi qatorlar bajarilib ulguradi, keyingilari esa bajarilmaydi:

```python
print("Birinchi qator")
prnt("Ikkinchi qator")
print("Uchinchi qator")
```

```output
Birinchi qator
Traceback (most recent call last):
  File "<kod>", line 2, in <module>
    prnt("Ikkinchi qator")
    ^^^^
NameError: name 'prnt' is not defined. Did you mean: 'print'?
```

Xato xabarini pastdan yuqoriga o'qing: `NameError` — Python `prnt` degan nomni tanimadi, `line 2` — xato 2-qatorda. Python hatto to'g'ri variantni ham taklif qilyapti: *Did you mean: 'print'?* («print demoqchimidingiz?»).

!!! warning "Katta va kichik harflar farq qiladi"
    Python uchun `print`, `Print` va `PRINT` — uch xil nom. Faqat `print` to'g'ri. `Print("Salom")` deb yozsangiz, `NameError` chiqadi.

## O'zingizni tekshiring

```quiz
? Quyidagi kod nimani chiqaradi?
| print("2 + 3")
- `5`
+ `2 + 3`
- `"2 + 3"`
- Xato chiqadi
> Qo'shtirnoq ichidagi hamma narsa oddiy matn — Python uni hisoblamaydi.

? *O'zbekiston* so'zini chiqarish uchun qaysi kod to'g'ri?
- `print('O'zbekiston')`
+ `print("O'zbekiston")`
- `print(O'zbekiston)`
- `Print("O'zbekiston")`
> Matn ichida `'` bo'lsa, uni qo'shaloq qo'shtirnoqqa olamiz.

? `#` belgisidan keyin yozilgan matn bilan Python nima qiladi?
- Ekranga chiqaradi
- Xato beradi
+ E'tiborsiz qoldiradi — bu izoh
- Keyingi qatorga ko'chiradi

? Bu kod nechta qator chiqaradi?
| print("A")
| print()
| print("B")
- 2 ta
+ 3 ta
- 1 ta
- 4 ta
> Bo'sh `print()` ham bitta (bo'sh) qator chiqaradi: `A`, bo'sh qator, `B`.

? `Print("Salom")` kodi qanday natija beradi?
- `Salom`
- `"Salom"`
+ `NameError` xatosi
- Hech narsa chiqmaydi
> Python katta-kichik harflarni farqlaydi: `Print` degan funksiya yo'q.
```

## Mashqlar

### 1. O'zim haqimda

Uchta `print()` yordamida o'zingiz haqingizda yozing: ismingiz, sinfingiz va sevimli faningiz.

```python
print("Ismim: ...")
```

```solution
print("Ismim: Aziza")
print("Sinfim: 7-A")
print("Sevimli fanim: informatika")
```

### 2. Rasm chizamiz

Faqat `print()` va belgilar yordamida archa chizing:

```output
    *
   ***
  *****
 *******
    |
```

```solution
print("    *")
print("   ***")
print("  *****")
print(" *******")
print("    |")
```

### 3. Xatolarni tuzating

Bu kodda uchta xato bor. Ishga tushiring, xato xabarini o'qing, tuzating va yana ishga tushiring — toki uchala qator ham chiqmaguncha.

```python
print("Salom)
Print("Men dasturchiman")
print('Men o'quvchiman')
```

```output
  File "<kod>", line 1
    print("Salom)
          ^
SyntaxError: unterminated string literal (detected at line 1)
```

```solution
print("Salom")
print("Men dasturchiman")
print("Men o'quvchiman")
```

### 4. Hisoblovchi dastur

Bitta `print()` bilan quyidagi natijani chiqaring. `48` sonini qo'lda yozmang — uni `12 * 4` deb Python'ga hisoblating.

```output
12 ta daftar 4 tadan: 48
```

```solution
print("12 ta daftar 4 tadan:", 12 * 4)
```
