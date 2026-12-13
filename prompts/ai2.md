# AI 2: Google Gemini — Gemini 4 Hydrogen
Огноо: 2026-12-13 · Шинэ, хоосон чатаар

## Prompt 1 (анхны)
Энэ Python модульд (calc.py) орчин үеийн pytest тестүүд бич: зааг утгууд,
алдааны замууд, parametrize ашигла. Спецификаци нь модулийн толгойн
docstring-д бий — тестийн хүлээлтийг КОДООС биш СПЕКААС гарга.
Нэг файл (test_calc.py) буцаа, `import calc` гэж импортло.

```python
"""
Лаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).

СПЕЦИФИКАЦИ (oracle):
  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",
                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.
  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);
                       хоосон жагсаалтад ValueError.
  scholarship(gpa_val, credits, has_violation):
                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;
                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.
                       gpa 0-4, credits 0+ гадуур бол ValueError.
  total_score(att, lab, quiz1, quiz2, exam):
                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,
                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.
                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.

АНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.
"""


def letter_grade(score):
    if score < 0 or score > 100:
        raise ValueError(f"Оноо 0-100 хооронд байх ёстой: {score}")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


_POINTS = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}


def gpa(scores):
    if not scores:
        raise ValueError("Дүнгүй голч бодох боломжгүй")
    return sum(_POINTS[letter_grade(s)] for s in scores) / len(scores)


def scholarship(gpa_val, credits, has_violation):
    if gpa_val < 0 or gpa_val > 4 or credits < 0:
        raise ValueError("Буруу оролт")
    if has_violation:
        return 0
    if gpa_val >= 3.8 and credits >= 15:
        return 100
    if gpa_val >= 3.4 and credits >= 12:
        return 70
    if gpa_val >= 3.0:
        return 50
    return 0


def total_score(att, lab, quiz1, quiz2, exam):
    if att < 0 or att > 10:
        raise ValueError("Ирц 0-10 хооронд")
    if lab < 0 or lab > 50:
        raise ValueError("Лаб 0-40 хооронд")
    if quiz1 < 0 or quiz1 > 10 or quiz2 < 0 or quiz2 > 10:
        raise ValueError("Сорил 0-10 хооронд")
    if exam < 0 or exam > 30:
        raise ValueError("Шалгалт 0-30 хооронд")
    return att + lab + quiz1 + quiz2 + exam
```

## Prompt 2 (давталт — хамралтаар чиглүүлсэн)
Чиний тестүүдийн pytest-cov гаралт:

    Name      Stmts   Miss Branch BrPart  Cover   Missing
    calc.py      39      0     30      0   100%

Missing багана хоосон — мөр, салааны хамралт бүрэн. Гэхдээ хамралт нь
спекийн заагуудыг бүгдийг шалгасныг баталдаггүй. Спекээс (docstring)
дутуу үлдсэн тохиолдлуудыг нэмж шалгах ШИНЭ тест функцүүд бич:
- total_score: талбар БҮРИЙН доод ба дээд зааг (яг зааг нь хүчинтэй,
  заагаас бага зэрэг гадна ValueError), бүх талбар дээд заагтаа байхад 100;
- gpa: мужаас гадуурх оноо орсон жагсаалт ValueError;
- scholarship: зөрчил=True үед бүх босго, gpa 3.8/3.4/3.0 ба credits 15/12
  заагийн хослолууд, gpa=4 ба credits=0 хүчинтэй зааг.
Хүлээлтийг КОДООС биш СПЕКААС гарга. Зөвхөн ШИНЭ тест функцүүдийг буцаа
(өмнөх файлыг давтахгүй, шинэ нэртэй), файлын төгсгөлд залгана.
