"""Лаб 13, Хэсэг B — calc.py-гийн шинж чанарт суурилсан тестүүд (Hypothesis).
Oracle = calc.py-гийн толгойн СПЕЦИФИКАЦИ."""
import pytest
from hypothesis import given, strategies as st

import calc

valid_score = st.floats(min_value=0, max_value=100, allow_nan=False)
GRADE_ORDER = {"F": 0, "D": 1, "C": 2, "B": 3, "A": 4}

# total_score-ийн спекийн муж: талбар -> (доод, дээд)
SPEC = {"att": (0, 10), "lab": (0, 40), "quiz1": (0, 10), "quiz2": (0, 10), "exam": (0, 30)}


@st.composite
def valid_total_args(draw):
    return {k: draw(st.floats(min_value=lo, max_value=hi, allow_nan=False)) for k, (lo, hi) in SPEC.items()}


# 1. Гаралтын олонлог
@given(score=valid_score)
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


# 2. Алдааны гэрээ: 0-100-аас гадуур бол ValueError
@given(score=st.floats(max_value=0, exclude_max=True, allow_nan=False, allow_infinity=False)
       | st.floats(min_value=100, exclude_min=True, allow_nan=False, allow_infinity=False))
def test_letter_grade_rejects_out_of_range(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# 3. Монотон: оноо өсөхөд дүн буурахгүй
@given(a=valid_score, b=valid_score)
def test_letter_grade_monotonic(a, b):
    lo, hi = sorted((a, b))
    assert GRADE_ORDER[calc.letter_grade(lo)] <= GRADE_ORDER[calc.letter_grade(hi)]


# 4. Муж/инвариант: голч 0-4 хооронд
@given(scores=st.lists(valid_score, min_size=1))
def test_gpa_in_range(scores):
    assert 0 <= calc.gpa(scores) <= 4


# 5. Метаморф: дарааллыг эргүүлэх, жагсаалтыг давхарлахад голч өөрчлөгдөхгүй
@given(scores=st.lists(valid_score, min_size=1))
def test_gpa_metamorphic_order_and_duplicate(scores):
    g = calc.gpa(scores)
    assert calc.gpa(scores[::-1]) == pytest.approx(g)
    assert calc.gpa(scores + scores) == pytest.approx(g)


# 6. Гаралтын олонлог + зөрчилтэй бол 0
@given(g=st.floats(min_value=0, max_value=4, allow_nan=False),
       credits=st.integers(min_value=0, max_value=200), violation=st.booleans())
def test_scholarship_output_set(g, credits, violation):
    result = calc.scholarship(g, credits, violation)
    assert result in {0, 50, 70, 100}
    if violation:
        assert result == 0


# 7. Монотон: gpa өсөхөд тэтгэлэг буурахгүй (кредит, зөрчил ижил)
@given(a=st.floats(min_value=0, max_value=4, allow_nan=False),
       b=st.floats(min_value=0, max_value=4, allow_nan=False),
       credits=st.integers(min_value=0, max_value=200))
def test_scholarship_monotonic_in_gpa(a, b, credits):
    lo, hi = sorted((a, b))
    assert calc.scholarship(lo, credits, False) <= calc.scholarship(hi, credits, False)


# 8. Муж/инвариант: хүчинтэй оролтод нийлбэр 0-100 хооронд
@given(args=valid_total_args())
def test_total_score_in_range(args):
    result = calc.total_score(**args)
    assert 0 <= result <= 100
    assert result == pytest.approx(sum(args.values()))


# 9. Алдааны гэрээ ТАЛБАР БҮРД: НЭГ талбар мужаас гадуур (доод БА дээд тал), бусад нь мужид -> ValueError
@pytest.mark.parametrize("field", list(SPEC))
@given(others=st.fixed_dictionaries({k: st.integers(lo, hi) for k, (lo, hi) in SPEC.items()}),
       below=st.booleans(), offset=st.integers(min_value=1))
def test_total_score_rejects_out_of_range(field, others, below, offset):
    lo, hi = SPEC[field]
    args = {**others, field: lo - offset if below else hi + offset}
    with pytest.raises(ValueError):
        calc.total_score(**args)
