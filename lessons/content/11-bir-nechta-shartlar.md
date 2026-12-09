---
title: Bir nechta shartlar: elif, and, or, not
part: shartlar
summary: if-elif-else zanjiri, shartlar tartibi, mantiqiy amallar, mustaqil tekshiruvlar, ichma-ich shartlar va match-case
minutes: 22
---

Ko'pincha tanlov ikki yo'l bilan cheklanmaydi: ball bo'yicha baho 2, 3, 4 yoki 5 bo'lishi mumkin; havo sovuq, salqin yoki issiq. Bunday hollarda `elif` va mantiqiy amallar yordam beradi.

## elif — aks holda, agar

`elif` (*else if* qisqartmasi) bir nechta shartni ketma-ket tekshirish imkonini beradi:

```python
ball = int(input("Ballingiz (0-100): "))
if ball >= 86:
    baho = 5
elif ball >= 71:
    baho = 4
elif ball >= 56:
    baho = 3
else:
    baho = 2
print("Bahongiz:", baho)
```

```stdin
78
```

```output
Ballingiz (0-100): 78
Bahongiz: 4
```

Python shartlarni **yuqoridan pastga** tekshiradi va birinchi `True` bo'lgan shartning qismini bajaradi. Qolgan shartlar umuman tekshirilmaydi. Hech biri bajarilmasa — `else` qismi ishlaydi.

## Shartlar tartibi muhim

Yuqoridagi shartlarni teskari tartibda yozsak nima bo'ladi?

```python
ball = 95
if ball >= 56:
    print("Baho: 3")
elif ball >= 71:
    print("Baho: 4")
elif ball >= 86:
    print("Baho: 5")
```

```output
Baho: 3
```

95 ball uchun «3» chiqdi! Sababi: `95 >= 56` sharti birinchi bo'lib `True` bo'ldi, qolganlariga navbat kelmadi. `elif` zanjirida **eng tor shartni birinchi** yozing.

## else shart emas

`else` qismi majburiy emas. U bo'lmasa va hech bir shart bajarilmasa, dastur shunchaki hech narsa qilmaydi:

```python
harorat = 15
if harorat < 0:
    print("Muzlash! Ehtiyot bo'ling.")
elif harorat < 10:
    print("Sovuq, issiq kiyining.")
elif harorat < 25:
    print("Salqin, kurtka oling.")
```

```output
Salqin, kurtka oling.
```

## Mantiqiy amallar: and, or, not

Bir nechta shartni birlashtirish uchun:

| Ifoda | Qachon `True` |
|---|---|
| `a and b` | **ikkalasi ham** `True` bo'lsa |
| `a or b` | **kamida bittasi** `True` bo'lsa |
| `not a` | `a` `False` bo'lsa (teskarisi) |

```python
yosh = 14
boyi = 150
print(yosh >= 12 and boyi >= 140)
print(yosh < 7 or yosh > 65)
print(not yosh > 18)
```

```output
True
False
True
```

Masalan, attraksionga 12 yoshdan katta **va** bo'yi 140 sm dan baland bolalar kiradi; chegirma esa 7 yoshdan kichik **yoki** 65 yoshdan katta kishilarga beriladi.

Oraliqni tekshirishda Python matematikadagi kabi «zanjir» yozishga ruxsat beradi:

```python
yosh = 14
if 12 <= yosh <= 17:
    print("O'smir")
```

```output
O'smir
```

`or` bilan bir nechta qiymatdan birini tekshirish mumkin. Lekin bunday hollarda `in` qisqaroq:

```python
kun = "shanba"
if kun == "shanba" or kun == "yakshanba":
    print("Dam olish kuni! 🎉")
if kun in ("shanba", "yakshanba"):
    print("Bu ham dam olish kuni!")
```

```output
Dam olish kuni! 🎉
Bu ham dam olish kuni!
```

!!! warning "Ko'p uchraydigan xato"
    `if kun == "shanba" or "yakshanba":` — bu **xato** yozuv: Python uni `(kun == "shanba") or ("yakshanba")` deb tushunadi, bo'sh bo'lmagan satr esa doim `True`. Natijada shart har doim bajariladi. To'g'risi: `kun == "shanba" or kun == "yakshanba"`.

## Bir nechta mustaqil tekshiruv

`elif` zanjirida faqat **bitta** yo'l bajariladi. Agar bir nechta shart bir vaqtda to'g'ri bo'lishi mumkin bo'lsa va har biri uchun alohida ish qilish kerak bo'lsa, alohida `if` lar yozing:

```python
sumkada = ["kitob", "daftar", "ruchka"]
if "kitob" in sumkada:
    print("Kitob — bor")
if "daftar" in sumkada:
    print("Daftar — bor")
if "lineyka" in sumkada:
    print("Lineyka — bor")
else:
    print("Lineyka esdan chiqibdi!")
```

```output
Kitob — bor
Daftar — bor
Lineyka esdan chiqibdi!
```

Ikkinchi va uchinchi `if` ni `elif` ga almashtirib ko'ring — faqat birinchi xabar chiqadi.

## Ichma-ich shartlar

Shart ichida yana shart bo'lishi mumkin:

```python
yosh = 15
chipta_bor = True
if yosh >= 12:
    if chipta_bor:
        print("Kirishingiz mumkin")
    else:
        print("Avval chipta oling")
else:
    print("12 yoshdan kichiklar kattalar bilan kiradi")
```

```output
Kirishingiz mumkin
```

Ichma-ich shartlar ko'paysa, kod o'qishga qiyin bo'ladi. Ko'p hollarda ularni `and` bilan bitta shartga birlashtirish mumkin: `if yosh >= 12 and chipta_bor:`.

## match-case

Bitta qiymatni ko'p variantlar bilan solishtirish uchun Python 3.10 dan boshlab `match` ishlatish mumkin. `|` — «yoki», `_` — «qolgan barcha holatlar»:

```python
kun = "chorshanba"
match kun:
    case "shanba" | "yakshanba":
        print("Dam olish kuni")
    case "juma":
        print("Hafta oxiri yaqin!")
    case _:
        print("Oddiy ish kuni")
```

```output
Oddiy ish kuni
```

## O'zingizni tekshiring

```quiz
? Bu kod nimani chiqaradi?
| print(True and False)
- `True`
+ `False`
- `TrueFalse`
- Xato chiqadi
> `and` uchun ikkala qiymat ham `True` bo'lishi kerak.

? Bu kod nimani chiqaradi?
| print(True or False)
+ `True`
- `False`
- `None`
- Xato chiqadi

? Bu kod nimani chiqaradi?
| x = 15
| if x > 10:
|     print("A")
| elif x > 5:
|     print("B")
| else:
|     print("C")
+ `A`
- `B`
- `A` va `B`
- `C`
> Birinchi to'g'ri shart `x > 10` — faqat uning qismi bajariladi.

? Bu kod nimani chiqaradi?
| print(not 5 > 3)
- `True`
+ `False`
- `5`
- Xato chiqadi
> `5 > 3` — `True`, `not` uni teskarisiga aylantiradi.

? Bu kod nimani chiqaradi?
| x = 3
| print(1 < x < 5)
+ `True`
- `False`
- `3`
- Xato chiqadi

? Bu kod nechta qator chiqaradi?
| x = 10
| if x > 5:
|     print("katta")
| if x > 8:
|     print("juda katta")
- 0 ta
- 1 ta
+ 2 ta
- Xato chiqadi
> Ikkalasi ham alohida `if` — har biri mustaqil tekshiriladi.
```

## Mashqlar

### 1. Baho

Foydalanuvchi ball kiritadi (0–100). Dastur bahoni chiqarsin: 86 va undan yuqori — 5, 71–85 — 4, 56–70 — 3, qolgani — 2. Ball 0 dan kichik yoki 100 dan katta bo'lsa, `Noto'g'ri ball` deb yozsin.

```solution
ball = int(input("Ball: "))
if ball < 0 or ball > 100:
    print("Noto'g'ri ball")
elif ball >= 86:
    print("Baho: 5")
elif ball >= 71:
    print("Baho: 4")
elif ball >= 56:
    print("Baho: 3")
else:
    print("Baho: 2")
```

```stdin
91
```

### 2. Kabisa yili

Kiritilgan yil kabisa yilimi? Qoida: yil 4 ga bo'linsa va 100 ga bo'linmasa — kabisa; 400 ga bo'linsa ham kabisa. Masalan, 2024 va 2000 — kabisa, 1900 va 2026 — kabisa emas.

```solution
yil = int(input("Yil: "))
if (yil % 4 == 0 and yil % 100 != 0) or yil % 400 == 0:
    print(yil, "— kabisa yili")
else:
    print(yil, "— kabisa yili emas")
```

```stdin
2024
```

### 3. Uchburchak

Uchta tomon uzunligi kiritiladi. Avval bunday uchburchak mavjudmi, tekshiring (har qanday ikki tomon yig'indisi uchinchisidan katta bo'lishi kerak). Mavjud bo'lsa, turini aniqlang: teng tomonli, teng yonli yoki turli tomonli.

```solution
a = float(input("a = "))
b = float(input("b = "))
c = float(input("c = "))
if a + b <= c or a + c <= b or b + c <= a:
    print("Bunday uchburchak mavjud emas")
elif a == b == c:
    print("Teng tomonli uchburchak")
elif a == b or b == c or a == c:
    print("Teng yonli uchburchak")
else:
    print("Turli tomonli uchburchak")
```

```stdin
5
5
8
```

### 4. Kalkulyator

Ikki son va amal belgisi (`+`, `-`, `*`, `/`) kiritiladi. Natijani chiqaring. Nolga bo'lishga urinilsa yoki noma'lum belgi kiritilsa, tushunarli xabar bering.

```solution
a = float(input("Birinchi son: "))
amal = input("Amal (+, -, *, /): ")
b = float(input("Ikkinchi son: "))
if amal == "+":
    print("Natija:", a + b)
elif amal == "-":
    print("Natija:", a - b)
elif amal == "*":
    print("Natija:", a * b)
elif amal == "/":
    if b == 0:
        print("Nolga bo'lib bo'lmaydi!")
    else:
        print("Natija:", a / b)
else:
    print("Noma'lum amal:", amal)
```

```stdin
12
/
0
```

### 5. Fasl

Oy raqami (1–12) kiritiladi. Dastur faslni aytsin: 12, 1, 2 — qish; 3–5 — bahor; 6–8 — yoz; 9–11 — kuz. Boshqa son kiritilsa — `Bunday oy yo'q`. `match-case` yoki `elif` bilan yeching.

```solution
oy = int(input("Oy raqami: "))
match oy:
    case 12 | 1 | 2:
        print("Qish")
    case 3 | 4 | 5:
        print("Bahor")
    case 6 | 7 | 8:
        print("Yoz")
    case 9 | 10 | 11:
        print("Kuz")
    case _:
        print("Bunday oy yo'q")
```

```stdin
4
```
