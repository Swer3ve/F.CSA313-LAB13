#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_29 = calc_.scholarship(gpa_val=3.4, credits=820, has_violation=None)
    assert var_29 == 70
    with pytest.raises(ValueError):
        calc_.gpa(scores=False)


def test_1():
    var_23 = calc_.gpa(scores=b"\x15\x18")
    assert var_23 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_2():
    var_29 = calc_.scholarship(gpa_val=True, credits=109, has_violation=None)
    assert var_29 == 0
    var_41 = calc_.total_score(
        att=var_29, lab=var_29, quiz1=var_29, quiz2=var_29, exam=var_29
    )
    assert var_41 == 0


def test_3():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-1)


def test_4():
    var_29 = calc_.scholarship(gpa_val=True, credits=109, has_violation=None)
    assert var_29 == 0


def test_5():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"#\xf9\xd7\xc1")


def test_6():
    var_22 = calc_.gpa(scores=b"Y")
    assert var_22 == pytest.approx(3.0, abs=0.01, rel=0.01)


def test_7():
    var_29 = calc_.scholarship(gpa_val=3.4, credits=820, has_violation=None)
    assert var_29 == 70
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-3762, credits=[], has_violation=2023)


def test_8():
    var_25 = [-2230.99, 3453, "`4d\x0c/7l^<+pxa_F"]
    with pytest.raises(ValueError):
        calc_.total_score(att=0, lab=True, quiz1=418, quiz2=var_25, exam=var_25)


def test_9():
    var_29 = calc_.scholarship(gpa_val=3.4, credits=820, has_violation=None)
    assert var_29 == 70
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=var_29,
            credits=-511.87,
            has_violation={"'*rR?QT(XB?K0\r-Rq", True, True},
        )


def test_10():
    var_29 = calc_.scholarship(gpa_val=3.4, credits=820, has_violation=None)
    assert var_29 == 70
    with pytest.raises(ValueError):
        calc_.total_score(att=-1007, lab=-1, quiz1=var_29, quiz2=var_29, exam=var_29)


def test_11():
    var_29 = calc_.scholarship(
        gpa_val=3.0, credits=False, has_violation=complex(1460.0, 1710.96)
    )
    assert var_29 == 0


def test_12():
    var_29 = calc_.scholarship(gpa_val=3.4, credits=820, has_violation=None)
    assert var_29 == 70
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_29, lab=var_29, quiz1=var_29, quiz2=var_29, exam=var_29
        )


def test_13():
    var_29 = calc_.scholarship(gpa_val=True, credits=109, has_violation=None)
    assert var_29 == 0
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_29, credits=-1947, has_violation=var_29)


def test_14():
    var_29 = calc_.scholarship(gpa_val=3.8, credits=1358, has_violation=None)
    assert var_29 == 100
    var_58 = calc_.letter_grade(score=var_29)
    assert var_58 == "A"


def test_15():
    var_25 = [-2230.99, 3453, "`4d\x0c/7l^<+pxa_F", False, -5906]
    with pytest.raises(ValueError):
        calc_.total_score(
            att=True,
            lab=585.91,
            quiz1=False,
            quiz2=var_25,
            exam=lambda *args, **kwargs: False,
        )


def test_16():
    var_29 = calc_.scholarship(gpa_val=True, credits=109, has_violation=None)
    assert var_29 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_29, lab=var_29, quiz1=var_29, quiz2=-954, exam=var_29)


def test_17():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"E\x96*\xc1>\x17\x88\x9c")


def test_18():
    var_29 = calc_.scholarship(gpa_val=True, credits=109, has_violation=None)
    assert var_29 == 0
    var_36 = ("[Z7;$Kr0O",)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_29, lab=var_29, quiz1=var_29, quiz2=1463, exam=var_36)


def test_19():
    var_36 = calc_.gpa(scores=[70, True])
    assert var_36 == pytest.approx(1.0, abs=0.01, rel=0.01)


def test_20():
    var_29 = calc_.scholarship(gpa_val=True, credits=109, has_violation=None)
    assert var_29 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_29,
            lab=-106,
            quiz1=[80, "DDДүнгүй голч бодох боломжгүй"],
            quiz2=(var_29,),
            exam=var_29,
        )


def test_21():
    var_29 = calc_.scholarship(gpa_val=True, credits=109, has_violation=None)
    assert var_29 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_29, lab=var_29, quiz1=var_29, quiz2=var_29, exam=-4324.07
        )


def test_22():
    var_29 = calc_.scholarship(gpa_val=True, credits=109, has_violation=None)
    assert var_29 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_29,
            lab=var_29,
            quiz1=-1263.71,
            quiz2=None,
            exam=complex(-2147.0, -2127.2),
        )


def test_23():
    var_29 = calc_.scholarship(gpa_val=3.4, credits=820, has_violation=None)
    assert var_29 == 70


def test_24():
    var_29 = True
    with pytest.raises(ValueError):
        calc_.total_score(att=var_29, lab=var_29, quiz1=var_29, quiz2=var_29, exam=1275)


@pytest.mark.xfail(strict=True)
def test_25():
    var_29 = calc_.scholarship(gpa_val=3.0, credits=1109.32, has_violation={})
    assert var_29 == 50
    calc_.scholarship(gpa_val=")NI\x0c(s/UcnJ", credits=var_29, has_violation=var_29)


def test_26():
    var_29 = calc_.scholarship(gpa_val=3.8, credits=1358, has_violation=None)
    assert var_29 == 100
