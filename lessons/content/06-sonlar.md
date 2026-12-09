---
title: Sonlar
part: ozgaruvchilar
summary: int va float, qisqa amallar (+=), turlarni almashtirish, input() bilan sonlar, yaxlitlash va math moduli
minutes: 20
---

Kompyuter — avvalo hisoblash mashinasi. Bu darsda Python'dagi sonlar bilan yaqinroq tanishamiz: ularning turlari, bir turdan boshqasiga o'tkazish, foydalanuvchidan son olish va matematik funksiyalar.

## Butun va o'nli sonlar

Python'da ikki asosiy son turi bor:

- `int` (*integer*) — butun sonlar: `7`, `-15`, `2026`;
- `float` — o'nli sonlar: `3.5`, `-0.25`, `2.0`.

```python
butun = 42
onli = 3.5
print(type(butun))
print(type(onli))
print(10 / 2)
print(3 * 1.5)
print(2 + 3.0)
```

```output
<class 'int'>
<class 'float'>
5.0
4.5
5.0
```

Amalda kamida bitta `float` qatnashsa yoki bo'lish (`/`) bajarilsa, natija `float` bo'ladi.

## Qisqa amallar

O'zgaruvchining qiymatini o'zgartirib, yana o'ziga yozish juda ko'p uchraydi. Buning uchun qisqa yozuvlar bor:

| Qisqa yozuv | To'liq yozuv |
|---|---|
| `x += 5` | `x = x + 5` |
| `x -= 5` | `x = x - 5` |
| `x *= 5` | `x = x * 5` |
| `x /= 5` | `x = x / 5` |
| `x //= 5` | `x = x // 5` |
| `x %= 5` | `x = x % 5` |
| `x **= 5` | `x = x ** 5` |

```python
hisob = 100
hisob += 20
print(hisob)
hisob -= 50
print(hisob)
hisob *= 3
print(hisob)
hisob //= 4
print(hisob)
hisob **= 2
print(hisob)
```

```output
120
70
210
52
2704
```

## Turlarni almashtirish

Qiymatni boshqa turga o'tkazish uchun tur nomi bilan atalgan funksiyalar ishlatiladi:

- `int(x)` — butun songa;
- `float(x)` — o'nli songa;
- `str(x)` — matnga.

```python
print(int("25") + 5)
print(float("3.5") * 2)
print(str(12) + "3")
print(int(9.99))
print(float(7))
```

```output
30
7.0
123
9
7.0
```

!!! warning "int() yaxlitlamaydi"
    `int(9.99)` natijasi `10` emas, `9`: `int()` kasr qismini shunchaki tashlab yuboradi. Yaxlitlash uchun `round()` ishlatiladi.

Son ko'rinishida bo'lmagan matnni songa aylantirib bo'lmaydi. `int()` esa nuqtali matnni ham qabul qilmaydi:

```python
print(int("3.5"))
```

```output
Traceback (most recent call last):
  File "<kod>", line 1, in <module>
    print(int("3.5"))
          ~~~^^^^^^^
ValueError: invalid literal for int() with base 10: '3.5'
```

Bunday holda avval `float()`, keyin `int()` qilinadi: `int(float("3.5"))` natijasi `3`.

## input() va sonlar

O'tgan darslardan bilasiz: `input()` har doim **matn** qaytaradi. Agar uni darhol son sifatida ishlatsak, xato chiqadi:

```python
yosh = input("Yoshingiz: ")
print(yosh + 1)
```

```stdin
13
```

```output
Yoshingiz: 13
Traceback (most recent call last):
  File "<kod>", line 2, in <module>
    print(yosh + 1)
          ~~~~~^~~
TypeError: can only concatenate str (not "int") to str
```

To'g'ri yo'l — kiritilgan matnni darhol songa aylantirish:

```python
yosh = int(input("Yoshingiz: "))
print("Kelasi yili", yosh + 1, "yoshda bo'lasiz")
```

```stdin
13
```

```output
Yoshingiz: 13
Kelasi yili 14 yoshda bo'lasiz
```

O'nli son kiritilishi mumkin bo'lsa, `float()` ishlating:

```python
a = float(input("Birinchi son: "))
b = float(input("Ikkinchi son: "))
print("Yig'indi:", a + b)
print("O'rtacha:", (a + b) / 2)
```

```stdin
7
2.5
```

```output
Birinchi son: 7
Ikkinchi son: 2.5
Yig'indi: 9.5
O'rtacha: 4.75
```

## Yaxlitlash va modul

- `round(x)` — eng yaqin butun songacha yaxlitlaydi;
- `round(x, n)` — verguldan keyin `n` ta xona qoldiradi;
- `abs(x)` — sonning moduli (ishorasiz qiymati).

```python
print(round(3.14159, 2))
print(round(7.8))
print(round(2.5))
print(round(3.5))
print(abs(-12))
```

```output
3.14
8
2
4
12
```

!!! info "Nega round(2.5) natijasi 2?"
    Python aniq o'rtadagi sonlarni (`.5`) **juft** songa qarab yaxlitlaydi: `2.5` → `2`, `3.5` → `4`. Bu «bankir yaxlitlashi» deyiladi va ko'p sonlarni qo'shganda xatolik to'planib ketmasligi uchun ishlatiladi.

## O'nli sonlar aniqligi

Kompyuter o'nli sonlarni ikkilik sanoq tizimida saqlaydi, shuning uchun ba'zi sonlar juda kichik xatolik bilan saqlanadi:

```python
print(0.1 + 0.2)
print(round(0.1 + 0.2, 2))
```

```output
0.30000000000000004
0.3
```

Bu Python'ning xatosi emas — deyarli barcha dasturlash tillarida shunday. Natijani chiqarishda `round()` yoki formatlashdan foydalaning.

## Foydali funksiyalar

```python
print(min(5, 2, 9))
print(max(5, 2, 9))
print(pow(2, 10))
print(divmod(17, 5))
```

```output
2
9
1024
(3, 2)
```

`divmod(a, b)` bir yo'la ikkita natija beradi: butun bo'linma (`a // b`) va qoldiq (`a % b`).

## math moduli

Murakkabroq matematik funksiyalar `math` **modulida** joylashgan. Modul — tayyor funksiyalar to'plami; undan foydalanish uchun dastur boshida `import` qilinadi.

```python
import math

print(math.sqrt(16))
print(math.pi)
print(math.ceil(4.2))
print(math.floor(4.8))
print(round(math.pi * 3 ** 2, 2))
```

```output
4.0
3.141592653589793
5
4
28.27
```

- `math.sqrt(x)` — kvadrat ildiz;
- `math.pi` — π soni;
- `math.ceil(x)` — yuqoriga yaxlitlash;
- `math.floor(x)` — pastga yaxlitlash.

## Sonlarni chiroyli chiqarish

f-string ichida sonlar uchun format ko'rsatish mumkin:

```python
narx = 1234567.891
ulush = 0.256
print(f"{narx:.2f}")
print(f"{narx:,.0f}")
print(f"{ulush:.1%}")
print(f"{7:03d}")
```

```output
1234567.89
1,234,568
25.6%
007
```

- `.2f` — verguldan keyin 2 xona;
- `,` — minglarni vergul bilan ajratish;
- `.1%` — foizda, 1 xona aniqlikda;
- `03d` — butun sonni 3 xonali qilib, bo'sh joylarni nol bilan to'ldirish.

!!! tip "Minglarni bo'sh joy bilan ajratish"
    Bizda summalar ko'pincha `1 234 568` ko'rinishida yoziladi. Buning uchun vergullarni almashtiring: `f"{narx:,.0f}".replace(",", " ")`.

## O'zingizni tekshiring

```quiz
? Bu kod nimani chiqaradi?
| print(int("7") + 3)
- `73`
+ `10`
- `7 + 3`
- Xato chiqadi
> `int("7")` matnni `7` soniga aylantiradi, keyin 3 qo'shiladi.

? `int(9.99)` natijasi?
+ `9`
- `10`
- `9.99`
- Xato chiqadi
> `int()` kasr qismini tashlab yuboradi, yaxlitlamaydi.

? `round(7.456, 1)` natijasi?
- `7.4`
+ `7.5`
- `7.46`
- `7`

? Bu kod nimani chiqaradi?
| x = 10
| x += 5
| x *= 2
| print(x)
- `20`
- `25`
+ `30`
- `15`
> Avval 10 + 5 = 15, keyin 15 * 2 = 30.

? Bu kod nimani chiqaradi?
| print("5" * 3)
- `15`
+ `555`
- `5 5 5`
- Xato chiqadi
> `"5"` — matn. Matnni songa ko'paytirish uni takrorlaydi.

? `type(7 / 7)` nimani qaytaradi?
- `<class 'int'>`
+ `<class 'float'>`
- `1`
- `<class 'str'>`
> Bo'lish natijasi har doim `float`: `7 / 7` = `1.0`.
```

## Mashqlar

### 1. Harorat

Foydalanuvchi Selsiy bo'yicha haroratni kiritadi, dastur uni Farengeytga aylantiradi: `F = C * 9 / 5 + 32`.

```python
c = float(input("Selsiy: "))
```

```stdin
25
```

```solution
c = float(input("Selsiy: "))
f = c * 9 / 5 + 32
print(f"{c} °C = {f} °F")
```

```stdin
25
```

### 2. Doira

Doira radiusini so'rang va uning yuzini (`π·r²`) hamda uzunligini (`2·π·r`) 2 xona aniqlikda chiqaring.

```solution
import math

r = float(input("Radius: "))
print(f"Yuzi: {math.pi * r ** 2:.2f}")
print(f"Uzunligi: {2 * math.pi * r:.2f}")
```

```stdin
5
```

### 3. Soniyalar

Foydalanuvchi soniyalar sonini kiritadi. Uni soat, daqiqa va soniyaga ajrating: `3725` → `1 soat 2 daqiqa 5 soniya`.

```solution
jami = int(input("Soniyalar: "))
soat = jami // 3600
daqiqa = jami % 3600 // 60
soniya = jami % 60
print(soat, "soat", daqiqa, "daqiqa", soniya, "soniya")
```

```stdin
3725
```

### 4. O'rtacha baho

Uchta fandan olingan baholarni so'rang va o'rtacha bahoni bir xona aniqlikda chiqaring: `5`, `4`, `4` → `4.3`.

```solution
a = int(input("1-baho: "))
b = int(input("2-baho: "))
c = int(input("3-baho: "))
print(f"O'rtacha: {(a + b + c) / 3:.1f}")
```

```stdin
5
4
4
```

### 5. Muddatli to'lov

Telefon narxi va necha oyga bo'lib to'lanishi kiritiladi. Har oylik to'lovni **yuqoriga** yaxlitlab (`math.ceil`) butun so'mda chiqaring.

```solution
import math

narx = int(input("Narxi: "))
oylar = int(input("Necha oyga: "))
print("Oylik to'lov:", math.ceil(narx / oylar), "so'm")
```

```stdin
2500000
7
```
