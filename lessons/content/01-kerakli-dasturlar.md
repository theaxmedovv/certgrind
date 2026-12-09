---
title: Kerakli dasturlar
part: ilk-qadamlar
summary: Python nima, kod qayerda yoziladi va qanday ishga tushiriladi: Python, VS Code va terminal
minutes: 10
---

Dasturlash — kompyuterga nima qilishni bosqichma-bosqich tushuntirish. Kompyuter faqat aniq buyruqlarni tushunadi, shuning uchun buyruqlarni maxsus tilda — **dasturlash tilida** yozamiz. Bu darslarda biz **Python** tilini o'rganamiz.

## Nega aynan Python?

- **Sodda.** Python kodi oddiy inglizcha gaplarga o'xshaydi, ortiqcha belgilar kam.
- **Kuchli.** Sun'iy intellekt, veb-saytlar, ma'lumotlar tahlili, Telegram botlar, o'yinlar va avtomatlashtirishda ishlatiladi.
- **Mashhur.** Dunyodagi eng ko'p ishlatiladigan tillardan biri — savollaringizga javobni internetdan tez topasiz.

Mana sizning birinchi Python kodingiz. Yashil **Ishga tushirish** tugmasini bosing:

```python
print("Salom, Python!")
```

Tabriklaymiz — siz kompyuterga birinchi buyrug'ingizni berdingiz! Endi qo'shtirnoq ichidagi matnni o'zgartiring (masalan, o'z ismingizni yozing) va yana ishga tushiring.

!!! info "Bu sahifadagi kod qayerda ishlaydi?"
    Darslardagi misollar to'g'ridan-to'g'ri brauzeringizda bajariladi — hech narsa o'rnatish shart emas. Birinchi marta Python yuklanishi uchun bir necha soniya kutasiz. Lekin haqiqiy dasturchi bo'lish uchun Python'ni o'z kompyuteringizga ham o'rnatgan ma'qul.

## Bizga nimalar kerak?

| Dastur | Vazifasi |
|---|---|
| **Python** (interpretator) | Kodimizni o'qiydi va qatorma-qator bajaradi |
| **Kod muharriri** (VS Code) | Kod yozish uchun qulay «daftar»: ranglar, maslahatlar, xatolarni ko'rsatish |
| **Terminal** | Dasturlarni matnli buyruqlar orqali ishga tushiradigan oyna |

## Python'ni o'rnatish

1. [python.org/downloads](https://www.python.org/downloads/) sahifasiga kiring va **Download Python 3.x** tugmasini bosing.
2. Yuklab olingan faylni ishga tushiring.
3. **Windows'da muhim:** o'rnatish oynasining pastidagi **Add python.exe to PATH** katakchasini belgilang, so'ng **Install Now** ni bosing.
4. O'rnatish tugagach, terminalni oching (Windows: `Win` tugmasi → «PowerShell»; macOS: «Terminal») va quyidagini yozing:

```text
python --version
```

Javob taxminan shunday bo'ladi: `Python 3.13.1`. macOS yoki Linux'da `python` topilmasa, `python3 --version` deb yozib ko'ring.

!!! warning "«Add to PATH» belgilanmagan bo'lsa"
    Terminal `python` buyrug'ini tanimaydi. O'rnatuvchini qayta ishga tushiring, **Modify** ni tanlang va **Add Python to environment variables** ni belgilang (yoki Python'ni qayta o'rnating).

## VS Code — kod muharriri

1. [code.visualstudio.com](https://code.visualstudio.com/) dan VS Code'ni yuklab, o'rnating.
2. Chap paneldagi **Extensions** (to'rtta kvadratcha belgisi) bo'limidan **Python** kengaytmasini o'rnating.
3. Kompyuteringizda `python-darslar` nomli papka yarating va VS Code'da **File → Open Folder** orqali oching.
4. Yangi fayl yarating: `salom.py`. Python fayllari doim **.py** bilan tugaydi.
5. Faylga `print("Salom, dunyo!")` deb yozing va o'ng yuqoridagi ▷ (**Run Python File**) tugmasini bosing. Natija pastda, terminalda chiqadi.

## Interaktiv rejim

Terminalda shunchaki `python` deb yozsangiz, **interaktiv rejim** ochiladi. Uning belgisi — `>>>`. Bu yerda har bir buyruq darhol bajariladi, xuddi kalkulyatordek:

```text
>>> 2 + 3
5
>>> print("Salom")
Salom
>>> exit()
```

Interaktiv rejim kichik narsalarni tez sinab ko'rish uchun qulay. Katta dasturlarni esa `.py` faylga yozib, saqlab qo'yamiz.

!!! tip "Esda tuting"
    Python — kodni bajaruvchi dastur (interpretator), VS Code — kod yoziladigan muharrir. Python fayllari `.py` kengaytmasi bilan saqlanadi. `python --version` o'rnatilgan versiyani ko'rsatadi, `>>>` esa interaktiv rejim belgisi.

## O'zingizni tekshiring

```quiz
? Python dastur fayllari qaysi kengaytma bilan saqlanadi?
- `.txt`
+ `.py`
- `.python`
- `.exe`
> Python fayllari `.py` bilan tugaydi, masalan, `salom.py`.

? Windows'da Python o'rnatayotganda qaysi katakchani belgilash muhim?
- Install for all users
+ Add python.exe to PATH
- Disable path length limit
- Use admin privileges
> «Add python.exe to PATH» belgilansa, terminal `python` buyrug'ini taniydi.

? O'rnatilgan Python versiyasini qaysi buyruq ko'rsatadi?
- `python --help`
- `print(version)`
+ `python --version`
- `pip version`

? Terminalda `>>>` belgisi nimani bildiradi?
- Xato yuz berganini
+ Python interaktiv rejimda buyruq kutayotganini
- Dastur tugaganini
- Fayl saqlanganini
> `>>>` — interaktiv rejim belgisi: yozilgan buyruq darhol bajariladi.
```

## Mashqlar

### 1. Kompyuteringizni tayyorlang

Python va VS Code'ni o'rnating. Terminalda `python --version` buyrug'ini bajaring va chiqqan versiyani daftaringizga yozib qo'ying.

### 2. Birinchi faylingiz

VS Code'da `men.py` faylini yarating va unga o'z ismingizni chiqaradigan kod yozing. Avval shu yerda sinab ko'ring:

```python
print("Mening ismim ...")
```

```solution
print("Mening ismim Aziza")
```

### 3. Interaktiv kalkulyator

Terminalda `python` deb yozib, interaktiv rejimga kiring va `12 * 12` hamda `100 - 37` ni hisoblang. Chiqish uchun `exit()` deb yozing.

```solution text
>>> 12 * 12
144
>>> 100 - 37
63
>>> exit()
```
