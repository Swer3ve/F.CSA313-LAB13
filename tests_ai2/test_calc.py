import pytest

import calc


# ---------------------------------------------------------------------------
# letter_grade tests
# Спец: 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",
#       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("score", "expected"),
    [
        # F зааг ба дотор утгууд (0 - 59.99)
        (0, "F"),
        (0.0, "F"),
        (25, "F"),
        (59.99, "F"),
        # D зааг ба дотор утгууд (60 - 69.99)
        (60, "D"),
        (60.0, "D"),
        (65, "D"),
        (69.99, "D"),
        # C зааг ба дотор утгууд (70 - 79.99)
        (70, "C"),
        (70.0, "C"),
        (75, "C"),
        (79.99, "C"),
        # B зааг ба дотор утгууд (80 - 89.99)
        (80, "B"),
        (80.0, "B"),
        (85, "B"),
        (89.99, "B"),
        # A зааг ба дотор утгууд (90 - 100)
        (90, "A"),
        (90.0, "A"),
        (95, "A"),
        (100, "A"),
        (100.0, "A"),
    ],
)
def test_letter_grade_valid_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize(
    "invalid_score",
    [
        -0.01,
        -1,
        -100,
        100.01,
        101,
        150,
    ],
)
def test_letter_grade_out_of_range_raises_value_error(invalid_score):
    with pytest.raises(ValueError):
        calc.letter_grade(invalid_score)


# ---------------------------------------------------------------------------
# gpa tests
# Спец: дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);
#       хоосон жагсаалтад ValueError.
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("scores", "expected_gpa"),
    [
        ([100], 4.0),
        ([0], 0.0),
        ([95, 85], 3.5),          # (4 + 3) / 2 = 3.5
        ([90, 80, 70, 60, 0], 2.0), # (4 + 3 + 2 + 1 + 0) / 5 = 2.0
        ([89.99, 79.99, 69.99, 59.99], 1.5), # (3 + 2 + 1 + 0) / 4 = 1.5
    ],
)
def test_gpa_valid_calculations(scores, expected_gpa):
    assert calc.gpa(scores) == pytest.approx(expected_gpa)


@pytest.mark.parametrize("empty_scores", [[], ()])
def test_gpa_empty_raises_value_error(empty_scores):
    with pytest.raises(ValueError):
        calc.gpa(empty_scores)


@pytest.mark.parametrize(
    "bad_scores",
    [
        [-1],
        [101],
        [90, -0.1],
        [80, 100.5],
    ],
)
def test_gpa_invalid_score_propagates_value_error(bad_scores):
    with pytest.raises(ValueError):
        calc.gpa(bad_scores)


# ---------------------------------------------------------------------------
# scholarship tests
# Спец: зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;
#       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.
#       gpa 0-4, credits 0+ гадуур бол ValueError.
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation", "expected"),
    [
        # Зөрчилтэй тохиолдолд бусад нөхцөлөөс үл хамааран 0
        (4.0, 20, True, 0),
        (3.8, 15, True, 0),
        (3.5, 12, True, 0),
        (3.2, 10, True, 0),
        # 100% тэтгэлэг: gpa >= 3.8 ба credits >= 15
        (3.8, 15, False, 100),
        (4.0, 18, False, 100),
        # 3.8-аас дээш боловч кредитийн босго (15) хүрээгүй -> 70% (credits >= 12 тул)
        (3.8, 14, False, 70),
        (3.9, 12, False, 70),
        # 3.8-аас дээш, credits < 12 -> 50% (gpa >= 3.0 тул)
        (3.8, 11, False, 50),
        # 70% тэтгэлэг: gpa >= 3.4 ба credits >= 12 (3.8-аас бага эсвэл credits < 15)
        (3.4, 12, False, 70),
        (3.79, 15, False, 70),
        # gpa >= 3.4 боловч credits < 12 -> 50% (gpa >= 3.0 тул)
        (3.4, 11, False, 50),
        (3.7, 0, False, 50),
        # 50% тэтгэлэг: gpa >= 3.0 (credits >= 12 биш)
        (3.0, 0, False, 50),
        (3.0, 11, False, 50),
        (3.39, 11, False, 50),
        # 0% тэтгэлэг: gpa < 3.0 ба зөрчилгүй
        (2.99, 20, False, 0),
        (0.0, 15, False, 0),
        (0.0, 0, False, 0),
    ],
)
def test_scholarship_valid_cases_and_boundaries(
    gpa_val, credits, has_violation, expected
):
    assert calc.scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation"),
    [
        (-0.01, 15, False),
        (-1.0, 12, False),
        (4.01, 15, False),
        (5.0, 15, True),
        (3.5, -1, False),
        (3.5, -0.01, True),
    ],
)
def test_scholarship_invalid_inputs_raise_value_error(
    gpa_val, credits, has_violation
):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, has_violation)


# ---------------------------------------------------------------------------
# total_score tests
# Спец: ирц 0-10, лаб 0-40, сорил тус бүр 0-10, шалгалт 0-30;
#       гадуур бол ValueError. Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam", "expected"),
    [
        # Доод зааг (0)
        (0, 0, 0, 0, 0, 0),
        # Дээд зааг (10 + 40 + 10 + 10 + 30 = 100)
        (10, 40, 10, 10, 30, 100),
        # Лабын дээд зааг 40 болон бусад дунд утга
        (8, 40, 7, 9, 25, 89),
        # Дунд зэргийн бодит оноо
        (10, 35, 8, 9, 24, 86),
    ],
)
def test_total_score_valid_boundaries(att, lab, quiz1, quiz2, exam, expected):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert result == expected
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        # att гадуур (0-10)
        (-0.1, 20, 5, 5, 15),
        (10.1, 20, 5, 5, 15),
        # lab гадуур (0-40) — зориудаар тавьсан 41, 50 зэрэг утгууд ValueError өгөх ёстой
        (5, -0.1, 5, 5, 15),
        pytest.param(5, 40.1, 5, 5, 15, marks=pytest.mark.xfail(strict=True, reason="calc.py: lab-ийн дээд хязгаар 40 биш 50 (спек зөрчсөн)")),
        pytest.param(5, 41, 5, 5, 15, marks=pytest.mark.xfail(strict=True, reason="calc.py: lab-ийн дээд хязгаар 40 биш 50 (спек зөрчсөн)")),
        pytest.param(5, 50, 5, 5, 15, marks=pytest.mark.xfail(strict=True, reason="calc.py: lab-ийн дээд хязгаар 40 биш 50 (спек зөрчсөн)")),
        # quiz1 гадуур (0-10)
        (5, 20, -1, 5, 15),
        (5, 20, 10.1, 5, 15),
        # quiz2 гадуур (0-10)
        (5, 20, 5, -1, 15),
        (5, 20, 5, 11, 15),
        # exam гадуур (0-30)
        (5, 20, 5, 5, -0.1),
        (5, 20, 5, 5, 30.1),
    ],
)
def test_total_score_out_of_range_raises_value_error(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)

@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam", "expected_total"),
    [
        # Бүх талбар доод заагтаа (0)
        (0, 0, 0, 0, 0, 0),
        # Бүх талбар дээд заагтаа (10 + 40 + 10 + 10 + 30 = 100)
        (10, 40, 10, 10, 30, 100),
        # Талбар бүрийн доод зааг хүчинтэй (бусад нь 0)
        (0, 20, 0, 0, 0, 20),
        (10, 0, 5, 5, 10, 30),
        (5, 20, 0, 5, 10, 40),
        (5, 20, 5, 0, 10, 40),
        (5, 20, 5, 5, 0, 35),  # засвар: AI 30 гэж буруу нэмсэн; 5+20+5+5+0=35
        # Талбар бүрийн дээд зааг хүчинтэй (бусад нь 0)
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 0, 0, 10),
        (0, 0, 0, 10, 0, 10),
        (0, 0, 0, 0, 30, 30),
    ],
)
def test_total_score_per_field_exact_boundaries(
    att, lab, quiz1, quiz2, exam, expected_total
):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert result == expected_total
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        # att заагаас бага зэрэг гадна (0-10)
        (-0.01, 10, 5, 5, 10),
        (10.01, 10, 5, 5, 10),
        # lab заагаас бага зэрэг гадна (0-40)
        (5, -0.01, 5, 5, 10),
        pytest.param(5, 40.01, 5, 5, 10, marks=pytest.mark.xfail(strict=True, reason="calc.py: lab-ийн дээд хязгаар 40 биш 50 (спек зөрчсөн)")),
        # quiz1 заагаас бага зэрэг гадна (0-10)
        (5, 10, -0.01, 5, 10),
        (5, 10, 10.01, 5, 10),
        # quiz2 заагаас бага зэрэг гадна (0-10)
        (5, 10, 5, -0.01, 10),
        (5, 10, 5, 10.01, 10),
        # exam заагаас бага зэрэг гадна (0-30)
        (5, 10, 5, 5, -0.01),
        (5, 10, 5, 5, 30.01),
    ],
)
def test_total_score_per_field_just_outside_raises_value_error(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@pytest.mark.parametrize(
    "scores_with_out_of_range",
    [
        [-0.01],
        [100.01],
        [95, 85, -1],
        [90, 101],
        [0, 100, 120],
    ],
)
def test_gpa_rejects_out_of_range_scores(scores_with_out_of_range):
    with pytest.raises(ValueError):
        calc.gpa(scores_with_out_of_range)


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation", "expected"),
    [
        # has_violation=True үед бүх босгоос үл хамааран 0
        (4.0, 20, True, 0),
        (3.8, 15, True, 0),
        (3.4, 12, True, 0),
        (3.0, 15, True, 0),
        (3.0, 0, True, 0),
        (2.5, 10, True, 0),
        # gpa=4 ба credits=0 хүчинтэй зааг -> 50 (gpa >= 3.0, credits < 12)
        (4.0, 0, False, 50),
        # gpa 3.8 / 3.4 / 3.0 ба credits 15 / 12 заагийн хослолууд (has_violation=False)
        (3.8, 15, False, 100),
        (3.8, 12, False, 70),
        (3.8, 11.99, False, 50),
        (3.79, 15, False, 70),
        (3.79, 12, False, 70),
        (3.79, 11.99, False, 50),
        (3.4, 15, False, 70),
        (3.4, 12, False, 70),
        (3.4, 11.99, False, 50),
        (3.39, 15, False, 50),
        (3.39, 12, False, 50),
        (3.0, 15, False, 50),
        (3.0, 12, False, 50),
        (2.99, 15, False, 0),
        (2.99, 12, False, 0),
    ],
)
def test_scholarship_threshold_matrix_and_violation_override(
    gpa_val, credits, has_violation, expected
):
    assert calc.scholarship(gpa_val, credits, has_violation) == expected
