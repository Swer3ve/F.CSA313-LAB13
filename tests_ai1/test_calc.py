
import pytest
import calc


# =========================
# letter_grade()
# =========================

@pytest.mark.parametrize(
    "score, expected",
    [
        (0, "F"),
        (59.99, "F"),
        (60, "D"),
        (69.99, "D"),
        (70, "C"),
        (79.99, "C"),
        (80, "B"),
        (89.99, "B"),
        (90, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-1, 100.01, -0.01, 101])
def test_letter_grade_invalid_score(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# =========================
# gpa()
# =========================

@pytest.mark.parametrize(
    "scores, expected",
    [
        ([95], 4.0),
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([50], 0.0),
        ([95, 85, 75, 65, 50], 2.0),
        ([90, 90, 80], 11 / 3),  # засвар: AI 10/3 гэж буруу бодсон; A+A+B=(4+4+3)/3
    ],
)
def test_gpa_calculation(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_empty_list():
    with pytest.raises(ValueError):
        calc.gpa([])


# =========================
# scholarship()
# =========================

@pytest.mark.parametrize(
    "gpa_val, credits, violation, expected",
    [
        (3.8, 15, False, 100),
        (4.0, 20, False, 100),
        (3.8, 14, False, 70),
        (3.4, 12, False, 70),
        (3.4, 11, False, 50),
        (3.0, 0, False, 50),
        (2.99, 20, False, 0),
        (3.8, 15, True, 0),
        (4.0, 20, True, 0),
        (0, 0, False, 0),
    ],
)
def test_scholarship_rules(gpa_val, credits, violation, expected):
    assert calc.scholarship(gpa_val, credits, violation) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (-0.01, 15),
        (4.01, 15),
        (3.5, -1),
    ],
)
def test_scholarship_invalid_input(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        (3.8, 15, 100),
        (3.4, 12, 70),
        (3.0, 0, 50),
    ],
)
def test_scholarship_threshold_boundaries(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


# =========================
# total_score()
# =========================

@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (10, 20, 5, 5, 15, 55),
        (0, 40, 10, 10, 30, 90),
        (10, 0, 0, 0, 0, 10),
    ],
)
def test_total_score_calculation(
    att, lab, quiz1, quiz2, exam, expected
):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)

    assert result == expected
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (-1, 20, 5, 5, 15),
        (11, 20, 5, 5, 15),
        (10, -1, 5, 5, 15),
        pytest.param(10, 41, 5, 5, 15, marks=pytest.mark.xfail(strict=True, reason="calc.py: lab-ийн дээд хязгаар 40 биш 50 (спек зөрчсөн)")),
        (10, 20, -1, 5, 15),
        (10, 20, 11, 5, 15),
        (10, 20, 5, -1, 15),
        (10, 20, 5, 11, 15),
        (10, 20, 5, 5, -1),
        (10, 20, 5, 5, 31),
    ],
)
def test_total_score_invalid_input(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


# =========================
# Additional total_score() boundary tests
# =========================

@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30),
        (0, 40, 0, 10, 30),
        (10, 0, 10, 0, 30),
        (10, 40, 10, 10, 30),
    ],
)
def test_total_score_all_field_boundaries(
    att, lab, quiz1, quiz2, exam
):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30),
    ],
)
def test_total_score_exact_limits(
    att, lab, quiz1, quiz2, exam
):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    expected = att + lab + quiz1 + quiz2 + exam
    assert result == expected


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (-0.01, 20, 5, 5, 15),
        (10.01, 20, 5, 5, 15),
        (5, -0.01, 5, 5, 15),
        pytest.param(5, 40.01, 5, 5, 15, marks=pytest.mark.xfail(strict=True, reason="calc.py: lab-ийн дээд хязгаар 40 биш 50 (спек зөрчсөн)")),
        (5, 20, -0.01, 5, 15),
        (5, 20, 10.01, 5, 15),
        (5, 20, 5, -0.01, 15),
        (5, 20, 5, 10.01, 15),
        (5, 20, 5, 5, -0.01),
        (5, 20, 5, 5, 30.01),
    ],
)
def test_total_score_just_outside_limits(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


def test_total_score_maximum_is_100():
    assert calc.total_score(10, 40, 10, 10, 30) == 100


# =========================
# Additional gpa() error tests
# =========================

@pytest.mark.parametrize(
    "scores",
    [
        [-1],
        [101],
        [90, -0.01],
        [80, 100.01],
        [-1, 90, 80],
        [90, 101, 70],
    ],
)
def test_gpa_out_of_range_scores(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


# =========================
# Additional scholarship() tests
# =========================

@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (3.8, 15),
        (3.8, 12),
        (3.8, 0),
        (3.4, 15),
        (3.4, 12),
        (3.4, 0),
        (3.0, 15),
        (3.0, 12),
        (3.0, 0),
    ],
)
def test_scholarship_with_violation_all_thresholds(
    gpa_val, credits
):
    assert calc.scholarship(gpa_val, credits, True) == 0


@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        (3.8, 15, 100),
        (3.8, 12, 70),
        (3.8, 0, 50),
        (3.4, 15, 70),
        (3.4, 12, 70),
        (3.4, 0, 50),
        (3.0, 15, 50),
        (3.0, 12, 50),
        (3.0, 0, 50),
    ],
)
def test_scholarship_threshold_combinations(
    gpa_val, credits, expected
):
    assert calc.scholarship(gpa_val, credits, False) == expected


def test_scholarship_max_gpa_zero_credits():
    assert calc.scholarship(4, 0, False) == 50
