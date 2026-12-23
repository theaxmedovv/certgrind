---
title: Dastur, interpretator va kompilyator
section: 1.1
summary: Kompyuter dasturni qanday tushunadi: mashina tili, kompilyatsiya va interpretatsiya, leksika, sintaksis va semantika
minutes: 10
---

Bu darslik 1-modulning eng nazariy qismi. Kod bu yerda kam, lekin imtihonda «bu atama nimani anglatadi?» degan savollar albatta uchraydi. Ularni bilsangiz, bu ballarni oson olasiz.

## Dastur va mashina tili

Kompyuter (aniqrog'i, protsessor) faqat juda oddiy buyruqlarni bajara oladi: ikki sonni qo'shish, xotiradan qiymat olish, solishtirish va hokazo. Bu buyruqlar to'plami **mashina tili** (instruction list, IL) deyiladi. U faqat raqamlardan iborat bo'lib, odam uchun o'qish juda qiyin.

Shuning uchun dasturlar odamga yaqin **yuqori darajali tillarda** (high-level language) yoziladi: Python, C, Java va boshqalar. Bunday tilda yozilgan matn **manba kod** (source code), u saqlangan fayl esa **manba fayl** (source file) deyiladi. Python manba fayllari odatda `.py` kengaytmasiga ega.

Manba kodni mashina tushunishi uchun uni mashina tiliga o'girish kerak. Buning ikki yo'li bor: **kompilyatsiya** va **interpretatsiya**.

## Kompilyatsiya va interpretatsiya

**Kompilyator** (compiler) manba kodni **bir marta, to'liq** mashina tiliga o'giradi va natijani alohida fayl (masalan, Windows'da `.exe`) qilib saqlaydi. Keyin dastur shu fayldan ishga tushadi, manba kod endi kerak emas.

**Interpretator** (interpreter) esa alohida fayl yaratmaydi. U manba kodni dastur **har safar ishga tushganda** o'qiydi va qatorma-qator tekshirib bajaradi.

| | Kompilyatsiya | Interpretatsiya |
|---|---|---|
| Qachon o'giriladi | bir marta, ishga tushirishdan oldin | har safar, ishlash vaqtida |
| Natija | bajariladigan fayl (mashina kodi) | alohida fayl yo'q |
| Tezlik | odatda tezroq ishlaydi | odatda sekinroq ishlaydi |
| Foydalanuvchiga nima kerak | faqat tayyor fayl | manba kod va interpretator |
| Boshqa platformada | qayta kompilyatsiya kerak | interpretator bo'lsa, o'sha kod ishlayveradi |

**Python — interpretatsiya qilinadigan til.** Python dasturini ishga tushirish uchun kompyuterda Python interpretatori o'rnatilgan bo'lishi kerak. Eng ko'p ishlatiladigan, «asosiy» (reference, canonical) interpretator **CPython** deb ataladi: u C tilida yozilgan.

!!! info "Qisqa tarix"
    Python'ni **Guido van Rossum** yaratgan (birinchi versiya 1991-yilda chiqqan). Til nomi ilondan emas, «Monty Python's Flying Circus» nomli komediya ko'rsatuvidan olingan. Python bepul va ochiq kodli, Windows, macOS va Linux'da birdek ishlaydi. Hozir **Python 3** ishlatiladi: Python 2 uchun yozilgan kod Python 3 da har doim ham ishlamaydi.

## Interpretator xatoni qanday topadi

Interpretator kodni qatorma-qator bajaradi. Ishlash vaqtida xato (exception) chiqsa, dastur o'sha joyda to'xtaydi. **Undan oldingi qatorlar esa allaqachon bajarilgan bo'ladi:**

```python
print("start")
print(10 / 0)
print("end")
```

```output
start
Traceback (most recent call last):
  File "<kod>", line 2, in <module>
    print(10 / 0)
          ~~~^~~
ZeroDivisionError: division by zero
```

`start` chiqdi, chunki 1-qator xatodan oldin bajarildi. `end` esa chiqmadi: dastur 2-qatorda to'xtadi.

**Sintaksis xatosi** (SyntaxError) bilan holat boshqacha. Python kodni bajarishdan oldin butun faylni o'qib tekshiradi. Faylning biror joyida qavs yopilmagan bo'lsa yoki qoidaga zid yozuv bo'lsa, **hech bir qator bajarilmaydi**, birinchisi ham:

```py
print("start")
print("end"      # SyntaxError
```

## Leksika, sintaksis va semantika

Har qanday til, xoh o'zbek tili, xoh Python bo'lsin, to'rt qismdan iborat:

| Atama | Ma'nosi | Python'da misol |
|---|---|---|
| **Alifbo** (alphabet) | ishlatish mumkin bo'lgan belgilar | harflar, raqamlar, `+`, `(`, `:` … |
| **Leksika** (lexis) | tildagi «so'zlar» lug'ati | `if`, `while`, `print`, `42`, `"salom"`, `+=` |
| **Sintaksis** (syntax) | so'zlardan to'g'ri gap tuzish qoidalari | `if x > 0:` to'g'ri, `if > x 0` noto'g'ri |
| **Semantika** (semantics) | gapning ma'noga ega bo'lish qoidalari | `10 / 0` grammatik jihatdan to'g'ri, lekin ma'nosiz |

Farqni eslab qolish uchun oddiy misol. «Kitob stol ustida» — to'g'ri gap. «Ustida stol kitob» — so'zlar to'g'ri, lekin tartibi xato: bu **sintaksis** xatosi. «Stol kitobni o'qidi» — grammatik jihatdan to'g'ri, lekin ma'nosiz: bu **semantika** xatosi.

Python'da sintaksis xatosini interpretator kodni ishga tushirishdan **oldin** topadi. Semantik xatolarning bir qismi esa faqat **ishlash vaqtida** chiqadi, masalan nolga bo'lish:

```python
x = 10
y = x - 10
print(x / y)
```

```output
Traceback (most recent call last):
  File "<kod>", line 3, in <module>
    print(x / y)
          ~~^~~
ZeroDivisionError: division by zero
```

Kodning har bir qatori sintaktik jihatdan to'g'ri. Xato faqat bajarilayotganda, `y` ning qiymati 0 ekani ma'lum bo'lganda chiqdi.

## Qanday yechiladi?

Bu bo'limdagi savollar odatda ta'rifni so'raydi. Masalan:

- *«Kodni qatorma-qator o'qib, darhol bajaradigan dastur qanday ataladi?»* → **interpretator**.
- *«Manba kodni bir marta mashina tiliga o'girib, bajariladigan fayl yaratadigan dastur?»* → **kompilyator**.
- *«Ko'rsatmalar ma'noga ega ekanini belgilaydigan qoidalar to'plami?»* → **semantika**.
- *«So'zlarni gapga birlashtirish qoidalari?»* → **sintaksis**.

Kod berilgan savollarda esa asosiy qoidani eslang: **ishlash vaqtidagi xatodan oldingi qatorlar bajariladi, sintaksis xatosida esa hech narsa bajarilmaydi.**

## Tuzoqlar

!!! warning "Ko'p uchraydigan xatolar"
    - Imtihon nuqtai nazaridan Python **interpretatsiya qilinadigan** til, kompilyatsiya qilinadigan emas.
    - Interpretator kodni **har safar** ishga tushirganda o'qiydi. Kompilyator esa bir marta o'giradi.
    - Kompilyatsiya qilingan dastur odatda tezroq ishlaydi, lekin uni har bir platforma uchun alohida kompilyatsiya qilish kerak.
    - Sintaksis xatosida birinchi qator ham bajarilmaydi. Ishlash vaqtidagi xatoda esa xatogacha bo'lgan qatorlar bajariladi.
    - CPython C tilida yozilgan. Python esa bepul va ochiq kodli.

## O'zingizni tekshiring

```quiz
? Manba kodni ishga tushirish vaqtida qatorma-qator o'qib bajaradigan dastur qanday ataladi?
- Kompilyator
+ Interpretator
- Assembler
- Debugger
> Interpretator alohida fayl yaratmaydi: kodni har safar o'qib bajaradi. Python shunday ishlaydi.

? So'zlarni to'g'ri ko'rsatmalarga birlashtirish qoidalari nima deyiladi?
- Leksika
+ Sintaksis
- Semantika
- Alifbo
> Leksika — so'zlar lug'ati, sintaksis — ularni birlashtirish qoidalari, semantika — ma'no.

? Bu kod nimani chiqaradi?
| print("A")
| print(1 / 0)
| print("B")
- Faqat `ZeroDivisionError` xatosi, hech narsa chiqmaydi
+ `A`, keyin `ZeroDivisionError` xatosi
- `A` va `B`
- `A`, `ZeroDivisionError` va `B`
> 1-qator xatodan oldin bajariladi. 2-qatorda dastur to'xtaydi, shuning uchun `B` chiqmaydi.

? Python'ning asosiy (reference) implementatsiyasi — CPython qaysi tilda yozilgan?
- Java
+ C
- Python
- JavaScript
> CPython C tilida yozilgan. Undan tashqari boshqa implementatsiyalar ham bor, lekin «canonical» Python — CPython.

? Interpretatsiyaning afzalligi qaysi?
- Dastur har doim kompilyatsiya qilinganidan tezroq ishlaydi
- Foydalanuvchiga interpretator kerak bo'lmaydi
+ Bir xil manba kod interpretatori bor har qanday platformada ishlaydi
- Kod faqat bir marta o'giriladi
> Kod har safar o'qiladi, shuning uchun interpretatori bor istalgan kompyuterda ishlayveradi. Tezlik esa kompilyatsiyaning afzalligi.

? Bu fayl ishga tushirilsa, nima bo'ladi?
| print("A")
| print("B"
- `A` chiqadi, keyin `SyntaxError`
+ Hech narsa chiqmaydi: `SyntaxError`
- `A` va `B` chiqadi
- `A` chiqadi, `B` o'rniga bo'sh qator
> Sintaksis xatosi kod bajarilishidan oldin topiladi, shuning uchun birinchi qator ham bajarilmaydi.
```
