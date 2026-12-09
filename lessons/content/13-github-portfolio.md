---
title: GitHub va portfolio
part: chekinish
summary: Git va GitHub nima, hisob ochish, repozitoriy yaratish, README yozish, kodni yuklash, .gitignore va yaxshi portfolio sirlari
minutes: 18
---

Siz allaqachon o'nlab kichik dasturlar yozdingiz. Ularni kompyuterning qaysidir papkasida yo'qotib qo'ymaslik, boshqalarga ko'rsatish va o'sishingizni kuzatish uchun dasturchilar **Git** va **GitHub** dan foydalanadi. Bu dars — dasturlashdan kichik «chekinish»: kod yozmaymiz, balki ish joyimizni tartibga keltiramiz.

## Nega portfolio kerak?

**Portfolio** — qilgan ishlaringiz to'plami. Rassomda rasmlar albomi bo'lgani kabi, dasturchida ham loyihalari to'plangan sahifa bo'ladi. U:

- o'rganish yo'lingizni ko'rsatadi — bir yildan keyin birinchi dasturlaringizga qarab, qanchalik o'sganingizni ko'rasiz;
- kodingizni xavfsiz saqlaydi — kompyuter buzilsa ham, hammasi internetda turadi;
- kelajakda o'qishga yoki ishga kirishda «men nima qila olaman» degan savolga eng yaxshi javob bo'ladi.

## Git va GitHub

Bu ikki nom ko'pincha adashtiriladi:

- **Git** — kompyuteringizdagi dastur. U loyihaning har bir saqlangan holatini eslab qoladi — xuddi o'yindagi «saqlash nuqtalari» kabi. Biror narsa buzilsa, oldingi holatga qaytish mumkin.
- **GitHub** — Git loyihalarini internetda saqlash va boshqalar bilan ulashish xizmati (sayt). Shunga o'xshash xizmatlar ham bor: GitLab, Bitbucket.

| Atama | Ma'nosi |
|---|---|
| repozitoriy (repo) | loyiha papkasi va uning butun tarixi |
| commit | loyiha holatini izoh bilan saqlash («saqlash nuqtasi») |
| push | kompyuterdagi commit'larni GitHub'ga yuborish |
| pull | GitHub'dagi yangiliklarni kompyuterga olish |
| clone | GitHub'dagi repozitoriydan kompyuterga nusxa olish |
| README.md | loyiha haqida ma'lumot beruvchi bosh sahifa |

## GitHub'da hisob ochish

1. [github.com](https://github.com/) saytiga kiring va **Sign up** tugmasini bosing.
2. Elektron pochtangiz, parol va **foydalanuvchi nomini** kiriting. Nom portfoliongiz manzilida ko'rinadi (`github.com/nomingiz`), shuning uchun jiddiyroq nom tanlang: `aziza-karimova` — yaxshi, `superqiz2012` — unchalik emas.
3. Pochtangizga kelgan kod bilan hisobni tasdiqlang.
4. Hisob xavfsizligi uchun **ikki bosqichli tasdiqlash** (2FA) ni yoqing.

!!! info "Yosh chegarasi"
    GitHub'dan foydalanish uchun kamida 13 yoshda bo'lish kerak. Yoshingiz kichik bo'lsa, ota-onangiz yoki ustozingiz bilan maslahatlashing — hozircha kodlaringizni kompyuterdagi alohida papkada tartibli saqlab boring.

## Birinchi repozitoriy

Eng oson yo'l — brauzer orqali:

1. GitHub'da o'ng yuqoridagi **+** → **New repository** ni bosing.
2. **Repository name**: `python-darslar`.
3. **Description**: `Python dasturlash asoslarini o'rganish jarayonidagi mashqlarim`.
4. **Public** (hamma ko'ra oladi) ni tanlang va **Add a README file** ni belgilang.
5. **Create repository** ni bosing.

Fayllarni yuklash uchun repozitoriy sahifasida **Add file → Upload files** ni bosing, `.py` fayllarni oynaga sudrab olib keling, pastda o'zgarish izohini yozing (masalan, `1–12-darslar mashqlari qo'shildi`) va **Commit changes** ni bosing. Tabriklaymiz — birinchi commit tayyor!

!!! tip "Fayllarni tartibli nomlang"
    Har bir darsning mashqlarini alohida faylga yozing: `02_hello_world.py`, `05_matnlar.py`, `09_for_tsikli.py`. Fayl nomlarida bo'sh joy va maxsus belgilar ishlatmang.

## README.md — loyihaning vizit kartasi

GitHub repozitoriy sahifasida `README.md` faylining mazmunini chiroyli ko'rinishda ko'rsatadi. Bu fayl **Markdown** tilida yoziladi — oddiy matn, unda bir nechta belgilar formatlash uchun ishlatiladi:

| Yozilishi | Natijasi |
|---|---|
| `# Sarlavha` | katta sarlavha |
| `## Kichik sarlavha` | kichikroq sarlavha |
| `**qalin**` | **qalin** matn |
| `- element` | ro'yxat elementi |
| `` `kod` `` | `kod` ko'rinishidagi matn |
| `[matn](https://...)` | havola |

Namuna:

```md
# Python darslari

Salom! Men Aziza, 7-sinf o'quvchisiman. Bu yerda Python
dasturlash tilini o'rganish jarayonidagi mashqlarim saqlanadi.

## Nimalarni o'rgandim

- o'zgaruvchilar, matnlar va sonlar
- ro'yxatlar va `for` tsikli
- shartlar: `if`, `elif`, `else`

## Loyihalar

- **Kalkulyator** — ikki son ustida to'rt amal
- **Sonni top** — kompyuter o'ylagan sonni topish o'yini
```

## Git buyruqlari

Brauzer orqali yuklash qulay, lekin dasturchilar odatda Git'ni to'g'ridan-to'g'ri kompyuterda ishlatadi. Buning uchun Git'ni [git-scm.com](https://git-scm.com/) dan o'rnating va terminalda tekshiring:

```text
git --version
```

Birinchi marta ismingiz va pochtangizni sozlang — ular har bir commit'da ko'rinadi:

```text
git config --global user.name "Aziza Karimova"
git config --global user.email "pochta@misol.uz"
```

Loyiha papkasini GitHub'dagi bo'sh repozitoriyga ulash (bu buyruqlarni GitHub yangi repozitoriy sahifasida o'zi ko'rsatadi):

```text
git init
git add .
git commit -m "Birinchi commit"
git branch -M main
git remote add origin https://github.com/FOYDALANUVCHI/python-darslar.git
git push -u origin main
```

Keyinchalik har safar o'zgarish kiritganingizda uchta buyruq yetarli:

```text
git add .
git commit -m "For tsikli mashqlari qo'shildi"
git push
```

- `git status` — qaysi fayllar o'zgarganini ko'rsatadi;
- `git log --oneline` — commit'lar tarixini ko'rsatadi.

Birinchi `push` da Git sizdan GitHub hisobingizga kirishni so'raydi — tasdiqlash brauzer orqali bo'ladi. VS Code'da esa bularning hammasini chap paneldagi **Source Control** (`Ctrl + Shift + G`) bo'limida tugmalar bilan bajarish mumkin.

## .gitignore — nimani yuklamaslik kerak

Loyihada GitHub'ga yuklanmasligi kerak bo'lgan fayllar bo'ladi: Python'ning vaqtinchalik fayllari, virtual muhit, maxfiy sozlamalar. Ularni `.gitignore` fayliga yozib qo'ysangiz, Git ularni e'tiborsiz qoldiradi:

```text
__pycache__/
.venv/
.env
*.log
```

!!! danger "Parol va kalitlarni hech qachon yuklamang"
    Parollar, tokenlar va API kalitlari repozitoriyga tushib qolmasin. Ochiq repozitoriydagi kalitni bir necha daqiqada maxsus botlar topib oladi. Tasodifan yuklab qo'ysangiz, faylni o'chirish yetarli emas (u Git tarixida qoladi) — kalitni darhol **almashtiring**.

## Yaxshi portfolio sirlari

- **Har bir loyihaga README** — u nima qiladi, qanday ishga tushiriladi, skrinshot.
- **Kichik va tez-tez commit** — ma'noli izoh bilan: `Kalkulyatorga bo'lish amali qo'shildi` — yaxshi, `update` yoki `asdf` — yomon.
- **Tartibli kod** — tushunarli nomlar, kerakli joyda izohlar.
- **Eng yaxshi ishlaringizni ajratib ko'rsating** — GitHub profilida 6 tagacha repozitoriyni «pin» qilish mumkin.
- **Profil README** — foydalanuvchi nomingiz bilan bir xil nomli repozitoriy yaratsangiz (`aziza-karimova/aziza-karimova`), uning README fayli profilingiz bosh sahifasida ko'rinadi.

Portfolio uchun g'oyalar — shu darslarning o'zidan: kalkulyator, «Sonni top» o'yini, test (viktorina) dasturi, xaridlar ro'yxati, baholar hisoblagichi.

## Python bilan README tayyorlaymiz

O'rganganlarimizni birlashtiramiz: dastur loyiha haqida so'raydi va tayyor Markdown matnini chiqaradi. Uni nusxalab, `README.md` ga qo'yish mumkin.

```python
ism = input("Ismingiz: ")
loyiha = input("Loyiha nomi: ")
tavsif = input("Qisqacha tavsif: ")
print(f"# {loyiha}\n")
print(tavsif + "\n")
print(f"Muallif: {ism}")
```

```stdin
Aziza Karimova
Kalkulyator
Ikki son ustida to'rt amalni bajaruvchi dastur.
```

```output
Ismingiz: Aziza Karimova
Loyiha nomi: Kalkulyator
Qisqacha tavsif: Ikki son ustida to'rt amalni bajaruvchi dastur.
# Kalkulyator

Ikki son ustida to'rt amalni bajaruvchi dastur.

Muallif: Aziza Karimova
```

## O'zingizni tekshiring

```quiz
? Git va GitHub ning farqi nimada?
+ Git — kompyuterdagi versiyalarni boshqarish dasturi, GitHub — loyihalarni internetda saqlash xizmati
- Ikkalasi bir xil narsa
- Git — sayt, GitHub — dastur
- GitHub faqat Python uchun ishlatiladi

? «Commit» nima?
- Repozitoriyni o'chirish
+ Loyiha holatini izoh bilan saqlash («saqlash nuqtasi»)
- Faylni boshqa papkaga ko'chirish
- GitHub'da hisob ochish

? `README.md` fayli nima uchun kerak?
- Python kodini ishga tushirish uchun
- Parollarni saqlash uchun
+ Loyiha haqida ma'lumot beruvchi bosh sahifa sifatida
- Xatolarni tuzatish uchun

? Qaysi faylni GitHub'ga **yuklamaslik** kerak?
- `kalkulyator.py`
- `README.md`
+ Parol va kalitlar yozilgan `.env` fayli
- `.gitignore`

? Kompyuterdagi commit'larni GitHub'ga yuboradigan buyruq qaysi?
- `git init`
- `git add .`
- `git status`
+ `git push`
```

## Mashqlar

### 1. Repozitoriy

GitHub'da hisob oching va `python-darslar` repozitoriysini yarating. 1–12-darslardagi mashqlaringizni har bir dars uchun alohida faylga (`02_hello_world.py`, `03_amallar.py` ...) yozib, repozitoriyga yuklang.

### 2. README

Repozitoriyingiz uchun `README.md` yozing: o'zingiz haqingizda bir-ikki gap, nimalarni o'rganganingiz (ro'yxat ko'rinishida) va qaysi fayl qaysi mavzuga tegishli ekani.

```solution md
# Python darslari

Men Bobur, 8-sinfda o'qiyman. Python'ni noldan o'rganyapman.

## Nimalarni o'rgandim

- `print()`, o'zgaruvchilar, matn va sonlar
- ro'yxatlar, `for` tsikli
- shartlar va xatolar bilan ishlash

## Fayllar

- `02_hello_world.py` — birinchi dasturlar
- `05_matnlar.py` — satrlar bilan ishlash
- `11_kalkulyator.py` — oddiy kalkulyator
```

### 3. README generatori

Yuqoridagi README generatorini yaxshilang: dastur loyihaning uchta imkoniyatini so'rasin va ularni `## Imkoniyatlar` sarlavhasi ostida Markdown ro'yxati (`- ...`) ko'rinishida chiqarsin. `for` tsiklidan foydalaning.

```solution
loyiha = input("Loyiha nomi: ")
imkoniyatlar = []
for i in range(1, 4):
    imkoniyatlar.append(input(f"{i}-imkoniyat: "))
print(f"# {loyiha}\n")
print("## Imkoniyatlar\n")
for imkoniyat in imkoniyatlar:
    print(f"- {imkoniyat}")
```

```stdin
Sonni top
kompyuter 1 dan 100 gacha son o'ylaydi
har urinishdan keyin maslahat beradi
urinishlar sonini sanaydi
```
