---
title: PCEP-30-02 imtihoni va savol turlari
section: kirish
summary: Imtihon qanday tuzilgan, qaysi modul qancha ball beradi va har bir savol turini qanday yechish kerak
minutes: 10
---

**PCEP** (Certified Entry-Level Python Programmer) — Python Institute'ning boshlang'ich darajadagi sertifikati. U Python asoslarini qanchalik tushunishingizni tekshiradi: sintaksis, operatorlar, shartlar, tsikllar, ro'yxat va lug'atlar, funksiyalar hamda xatolar. Bu darsliklar imtihonning har bir mavzusini qisqa tushuntiradi va shu mavzudagi savol **qanday yechilishini** ko'rsatadi.

## Imtihon qanday tuzilgan

| Ko'rsatkich | Qiymat |
|---|---|
| Savollar soni | 30 ta |
| Vaqt | 40 daqiqa |
| O'tish bali | 70% (taxminan 21 ta to'g'ri javob) |
| Imtihon tili | ingliz tili |

Savollar to'rtta moduldan olinadi. Har bir modulning ulushi har xil:

| Modul | Mavzu | Ulushi | 30 ta savoldan |
|---|---|---|---|
| 1 | Dasturlash asoslari: interpretator, literallar, operatorlar, `print()` va `input()` | 18% | ~5 ta |
| 2 | Boshqaruv oqimi: `if`, `while`, `for` | 29% | ~9 ta |
| 3 | Kolleksiyalar: ro'yxat, tuple, lug'at, satr | 25% | ~8 ta |
| 4 | Funksiyalar va xatolar (exception) | 28% | ~8 ta |

!!! tip "Nimadan boshlash kerak?"
    Eng ko'p savol 2- va 4-modullardan keladi. Lekin 1-modulni (operatorlar, ustuvorlik) yaxshi bilmasangiz, boshqa modullardagi kodni ham to'g'ri hisoblay olmaysiz. Shuning uchun darsliklarni tartib bilan o'qing.

## Savol turlari

Imtihonda bir necha xil savol bo'ladi. Bizning PCEP testlarimizda ham xuddi shu turlar bor:

- **Bitta javobli** (single choice) — 4 ta variantdan bittasi to'g'ri.
- **Bir nechta javobli** (multiple choice) — matnda *«Select two answers»* kabi yozuv turadi: aynan shuncha variantni belgilash kerak.
- **Sudrab joylash** (drag and drop): moslashtirish (literal → ma'lumot turi), tartiblash (operatorlar ustuvorligi) yoki guruhlash (to'g'ri / noto'g'ri nomlar).
- **Kodni to'ldirish** (code gap / code insertion) — kod ichidagi bo'sh joyga to'g'ri bo'lakni qo'yish.

Ko'p savollar bitta narsani so'raydi: *«Bu kod nimani chiqaradi?»* (*What is the expected output of the following code?*). Shuning uchun eng muhim ko'nikma — kodni xayolda (yoki qog'ozda) qatorma-qator bajarish.

## Kodni qatorma-qator bajarish

Kod savolini yechishning ishonchli usuli — har bir qatordan keyin o'zgaruvchilar qiymatini yozib borish:

```python
x = 3
y = x * 2
x = y - x
print(x, y)
```

```output
3 6
```

1. `x = 3` → `x` = 3.
2. `y = x * 2` → `y` = 6.
3. `x = y - x` → o'ng tomon avval hisoblanadi: 6 − 3 = 3, demak `x` = 3.
4. `print(x, y)` ikkala qiymatni **bo'sh joy** bilan ajratib chiqaradi: `3 6`.

Javob variantlarini kod bajarilgandan **keyin** o'qing. Avval variantlarga qarasangiz, ko'zingizga «tanish» ko'ringan noto'g'ri javobni tanlab qo'yish oson.

## «Select two answers» savollari

Bunday savolda har bir variantni alohida tekshiring: *«bu gap to'g'rimi?»*. To'g'ri deb topilganlar soni so'ralgan songa teng bo'lishi kerak. Bizning testlarda savol faqat **barcha** to'g'ri javob belgilangandagina to'g'ri hisoblanadi.

Masalan: *Qaysi ikkitasi to'g'ri o'zgaruvchi nomi?* `2name`, `_name`, `my-name`, `name2`. Raqam bilan boshlangan nom va chiziqcha (`-`) ishlatilgan nom mumkin emas. Demak javob: `_name` va `name2`.

```python
_name = 1
name2 = 2
print(_name + name2)
```

```output
3
```

## Javob «xato chiqadi» bo'lishi ham mumkin

Ba'zi savollarda to'g'ri javob — *«kod xato (exception) bilan to'xtaydi»*. Masalan, matnga sonni `+` bilan qo'shib bo'lmaydi:

```python
print("Age: " + 15)
```

```output
Traceback (most recent call last):
  File "<kod>", line 1, in <module>
    print("Age: " + 15)
          ~~~~~~~~^~~~
TypeError: can only concatenate str (not "int") to str
```

Kodni bajarayotganda har bir qatorda o'zingizdan so'rang: *bu amal shu turdagi qiymatlar uchun mumkinmi?*

## Vaqtni taqsimlash

40 daqiqaga 30 ta savol — bir savolga o'rtacha **80 soniya**. Qiyin savolda to'xtab qolmang: uni belgilab qo'yib, keyingisiga o'ting va oxirida qaytib keling. Javobsiz savol qoldirmang: taxminiy javob ham bo'sh joydan yaxshi.

## O'zingizni tekshiring

```quiz
? PCEP-30-02 imtihonida nechta savol bor?
- 20 ta
+ 30 ta
- 40 ta
- 45 ta
> 30 ta savol, 40 daqiqa, o'tish bali 70%.

? Qaysi modulning ulushi eng katta?
- 1-modul: dasturlash asoslari
+ 2-modul: boshqaruv oqimi
- 3-modul: kolleksiyalar
- 4-modul: funksiyalar va xatolar
> 2-modul — 29%. Undan keyin 4-modul (28%) va 3-modul (25%).

? Bu kod nimani chiqaradi?
| a = 5
| a = a + 1
| print(a * 2)
- `10`
- `11`
+ `12`
- `a * 2`
> Avval `a` 6 ga teng bo'ladi, keyin `6 * 2` hisoblanadi: `12`.

? Savolda «Select two answers» deb yozilgan. Nechta variant belgilaysiz?
- Bittasini — eng to'g'risini
+ Aynan ikkitasini
- To'g'ri deb o'ylaganlarning hammasini
- Kamida uchtasini
> So'ralgan son bilan belgilanganlar soni teng bo'lishi kerak.

? Bu kod nimani chiqaradi?
| x = 4
| y = x
| x = x + 1
| print(x, y)
- `5 5`
+ `5 4`
- `4 4`
- `4 5`
> `y = x` paytida `y` ga 4 yoziladi. Keyin `x` o'zgaradi, `y` esa 4 bo'lib qoladi.
```
