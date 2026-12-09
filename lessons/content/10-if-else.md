---
title: Shartlar: if va else
part: shartlar
summary: Taqqoslash amallari, True va False, if va if-else tuzilishi, satr va ro'yxatlar bilan shartlar, tsikl ichida shart
minutes: 22
---

Hozirgacha dasturlarimiz har safar bir xil ishni bajardi. Haqiqiy dasturlar esa vaziyatga qarab **qaror qabul qiladi**: parol to'g'ri bo'lsa — kirishga ruxsat beradi, ball yetarli bo'lsa — «o'tdi» deydi. Buning uchun `if` (agar) va `else` (aks holda) ishlatiladi.

## Taqqoslash amallari

Shart — bu javobi «ha» yoki «yo'q» bo'lgan savol. Python'da u ko'pincha taqqoslash orqali yoziladi:

| Amal | Ma'nosi | Misol | Natija |
|---|---|---|---|
| `==` | teng | `5 == 5` | `True` |
| `!=` | teng emas | `5 != 3` | `True` |
| `>` | katta | `5 > 3` | `True` |
| `<` | kichik | `5 < 3` | `False` |
| `>=` | katta yoki teng | `5 >= 5` | `True` |
| `<=` | kichik yoki teng | `4 <= 3` | `False` |

```python
yosh = 13
print(yosh == 13)
print(yosh != 13)
print(yosh > 18)
print(yosh <= 13)
print("olma" == "olma")
print(10 == 10.0)
```

```output
True
False
False
True
True
True
```

!!! warning "= va == ni adashtirmang"
    Bitta `=` — qiymat berish (`yosh = 13`), ikkita `==` — taqqoslash (`yosh == 13`). Shart ichida `=` yozilsa, Python xato beradi va hatto to'g'risini taklif qiladi.

```python
yosh = 13
if yosh = 13:
    print("13 yosh")
```

```output
  File "<kod>", line 2
    if yosh = 13:
       ^^^^^^^^^
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
```

## Mantiqiy tur: True va False

Taqqoslash natijasi — `bool` turidagi qiymat: `True` (rost) yoki `False` (yolg'on). `bool()` funksiyasi istalgan qiymatni mantiqiy qiymatga aylantiradi. Qoida oddiy: `0`, bo'sh satr `""` va bo'sh ro'yxat `[]` — `False`, qolgan deyarli hamma narsa — `True`.

```python
print(type(True))
print(bool(0))
print(bool(42))
print(bool(""))
print(bool("salom"))
print(bool([]))
print(bool([1, 2]))
```

```output
<class 'bool'>
False
True
False
True
False
True
```

## if — agar

`if` dan keyin shart, so'ng ikki nuqta yoziladi. Shart `True` bo'lsa, chekinish bilan yozilgan qatorlar bajariladi; `False` bo'lsa — tashlab o'tiladi.

```python
harorat = 32
if harorat > 30:
    print("Bugun juda issiq!")
    print("Ko'proq suv iching.")
print("Ob-havo ma'lumoti tugadi.")
```

```output
Bugun juda issiq!
Ko'proq suv iching.
Ob-havo ma'lumoti tugadi.
```

`harorat` ni `20` ga o'zgartirib, qayta ishga tushiring: chekinishli ikki qator chiqmaydi, oxirgi qator esa baribir chiqadi — u `if` ga tegishli emas.

## if-else — agar, aks holda

Shart bajarilmaganda ham biror ish qilish kerak bo'lsa, `else` qo'shiladi. Ikki yo'ldan **faqat bittasi** bajariladi.

```python
son = int(input("Son kiriting: "))
if son % 2 == 0:
    print(f"{son} — juft son")
else:
    print(f"{son} — toq son")
```

```stdin
17
```

```output
Son kiriting: 17
17 — toq son
```

## Satrlarni taqqoslash

Satrlarni taqqoslashda katta-kichik harf farqlanadi. Foydalanuvchi javobini tekshirishda uni avval `lower()` bilan kichik harfga, `strip()` bilan ortiqcha bo'sh joylarsiz holga keltirib olish odat:

```python
javob = "Toshkent"
print(javob == "toshkent")
print(javob.lower() == "toshkent")
```

```output
False
True
```

```python
javob = input("O'zbekiston poytaxti qaysi shahar? ")
if javob.strip().lower() == "toshkent":
    print("To'g'ri! 🎉")
else:
    print("Xato. To'g'ri javob: Toshkent")
```

```stdin
TOSHKENT
```

```output
O'zbekiston poytaxti qaysi shahar? TOSHKENT
To'g'ri! 🎉
```

## in va not in

Element ro'yxatda bor-yo'qligini tekshirish uchun `in` va `not in` ishlatiladi:

```python
taqiqlangan = ["yong'oq", "sut"]
taom = "sut"
if taom in taqiqlangan:
    print(f"Diqqat: {taom} sizga mumkin emas!")
else:
    print("Yoqimli ishtaha!")
```

```output
Diqqat: sut sizga mumkin emas!
```

```python
royxat = ["Aziza", "Bobur"]
ism = "Jasur"
if ism not in royxat:
    royxat.append(ism)
print(royxat)
```

```output
['Aziza', 'Bobur', 'Jasur']
```

## Bo'sh ro'yxatni tekshirish

Bo'sh ro'yxat `False` hisoblangani uchun uni shart sifatida to'g'ridan-to'g'ri yozish mumkin:

```python
buyurtmalar = []
if buyurtmalar:
    print(f"{len(buyurtmalar)} ta buyurtma bor")
else:
    print("Hozircha buyurtma yo'q")
```

```output
Hozircha buyurtma yo'q
```

## Tsikl ichida shart

Shartlar tsikllar bilan birga ayniqsa kuchli: har bir element uchun alohida qaror qabul qilinadi.

```python
ballar = [85, 42, 97, 60, 33]
otganlar = 0
for ball in ballar:
    if ball >= 60:
        print(f"{ball} — o'tdi")
        otganlar += 1
    else:
        print(f"{ball} — o'tmadi")
print("O'tganlar soni:", otganlar)
```

```output
85 — o'tdi
42 — o'tmadi
97 — o'tdi
60 — o'tdi
33 — o'tmadi
O'tganlar soni: 3
```

Ro'yxat generatoriga ham shart qo'shish mumkin — faqat shartga mos elementlar olinadi:

```python
ballar = [85, 42, 97, 60, 33]
yuqori = [b for b in ballar if b >= 60]
print(yuqori)
```

```output
[85, 97, 60]
```

## Qisqa shartli ifoda

Shartga qarab ikki qiymatdan birini tanlash kerak bo'lsa, bir qatorda yozish mumkin: `A if shart else B`.

```python
ball = 72
holat = "o'tdi" if ball >= 60 else "o'tmadi"
print(holat)
```

```output
o'tdi
```

!!! tip "Chekinishni kuzating"
    `if` va `else` bir xil chekinishda, ularning ichidagi qatorlar esa 4 ta bo'sh joy ichkarida yoziladi. Tsikl ichidagi shartda esa — 8 ta. VS Code'da `Tab` tugmasi 4 ta bo'sh joy qo'yadi (bu sahifadagi muharrirda ham).

## O'zingizni tekshiring

```quiz
? Bu kod nimani chiqaradi?
| print(10 == 10.0)
+ `True`
- `False`
- `10`
- Xato chiqadi

? `bool("")` qiymati?
- `True`
+ `False`
- `""`
- Xato chiqadi
> Bo'sh satr, `0` va bo'sh ro'yxat `False` hisoblanadi.

? Bu kod nimani chiqaradi?
| x = 7
| if x % 2 == 0:
|     print("juft")
| else:
|     print("toq")
- `juft`
+ `toq`
- `juft` va `toq`
- Hech narsa
> 7 % 2 = 1, shart bajarilmadi, `else` qismi ishladi.

? Qaysi belgi ikki qiymatni **taqqoslaydi**?
- `=`
+ `==`
- `!`
- `=>`

? Bu kod nimani chiqaradi?
| print("Ali" == "ali")
- `True`
+ `False`
- `Ali`
- Xato chiqadi
> Katta va kichik harflar farqlanadi.

? Bu kod nimani chiqaradi?
| x = 5
| print("katta" if x > 10 else "kichik")
- `katta`
+ `kichik`
- `True`
- `5`
```

## Mashqlar

### 1. Kirish chiptasi

Muzeyga kirish 15 000 so'm, 7 yoshgacha bo'lgan bolalar uchun bepul. Foydalanuvchi yoshini kiritadi — dastur chipta narxini aytadi.

```python
yosh = int(input("Yoshingiz: "))
```

```stdin
6
```

```solution
yosh = int(input("Yoshingiz: "))
if yosh < 7:
    print("Siz uchun kirish bepul!")
else:
    print("Chipta narxi: 15 000 so'm")
```

```stdin
6
```

### 2. Maxfiy so'z

Dasturda maxfiy so'z saqlangan. Foydalanuvchi so'zni kiritadi: to'g'ri bo'lsa `Xush kelibsiz!`, aks holda `Maxfiy so'z noto'g'ri`. Katta-kichik harf va ortiqcha bo'sh joylar xalaqit bermasin.

```solution
MAXFIY = "kungaboqar"
soz = input("Maxfiy so'z: ")
if soz.strip().lower() == MAXFIY:
    print("Xush kelibsiz!")
else:
    print("Maxfiy so'z noto'g'ri")
```

```stdin
  Kungaboqar
```

### 3. Musbat sonlar

`[4, -2, 7, 0, -9, 12, -1]` ro'yxatidagi musbat sonlar nechta ekanini va ularning yig'indisini toping. Natija: `3 ta, yig'indisi 23`.

```solution
sonlar = [4, -2, 7, 0, -9, 12, -1]
soni = 0
yigindi = 0
for son in sonlar:
    if son > 0:
        soni += 1
        yigindi += son
print(f"{soni} ta, yig'indisi {yigindi}")
```

### 4. Foydalanuvchi nomi

Saytda `["aziza", "bobur", "dilnoza"]` nomlari band. Foydalanuvchi yangi nom kiritadi — nom band bo'lsa `Bu nom band`, aks holda `Nom bo'sh, ro'yxatga qo'shildi` deb javob bering va nomni ro'yxatga qo'shing. `Bobur` ham band hisoblansin.

```solution
bandlar = ["aziza", "bobur", "dilnoza"]
nom = input("Yangi nom: ").strip().lower()
if nom in bandlar:
    print("Bu nom band")
else:
    bandlar.append(nom)
    print("Nom bo'sh, ro'yxatga qo'shildi")
print(bandlar)
```

```stdin
Bobur
```

### 5. Kattasi qaysi?

Ikki son kiritiladi. `max()` dan foydalanmasdan, `if-else` bilan kattasini chiqaring.

```solution
a = float(input("a = "))
b = float(input("b = "))
if a > b:
    print("Kattasi:", a)
else:
    print("Kattasi:", b)
```

```stdin
12
7.5
```
