#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_40 = calc_.gpa(scores=[70])
    assert var_40 == pytest.approx(2.0, abs=0.01, rel=0.01)


def test_1():
    var_17 = calc_.letter_grade(score=0)
    assert var_17 == "F"


def test_2():
    with pytest.raises(ValueError):
        calc_.gpa(scores={3, -432.37})


def test_3():
    with pytest.raises(ValueError):
        calc_.gpa(scores=[])


def test_4():
    var_17 = calc_.letter_grade(score=2)
    assert var_17 == "F"
    var_28 = lambda *args, **kwargs: [2734.95, "1YO(gf:"]
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-1103.34, lab=var_17, quiz1=var_17, quiz2=var_28, exam=var_17
        )


def test_5():
    var_21 = calc_.gpa(scores={97.599999999999})
    assert var_21 == pytest.approx(4.0, abs=0.01, rel=0.01)
    var_47 = calc_.total_score(
        att=var_21, lab=var_21, quiz1=False, quiz2=var_21, exam=var_21
    )
    assert var_47 == pytest.approx(16.0, abs=0.01, rel=0.01)


def test_6():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x048\x85\xcb[Y\x06\xb9")


def test_7():
    var_21 = calc_.gpa(scores=(False,))
    assert var_21 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_25 = calc_.scholarship(gpa_val=var_21, credits=var_21, has_violation=var_21)
    assert var_25 == 0


def test_8():
    var_22 = -116.87158379736633
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=var_22, quiz1=None, quiz2=-1, exam=1839)


def test_9():
    var_21 = calc_.gpa(scores=[False])
    assert var_21 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_47 = calc_.total_score(
        att=var_21, lab=var_21, quiz1=False, quiz2=var_21, exam=var_21
    )
    assert var_47 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_72 = calc_.scholarship(gpa_val=var_21, credits=var_47, has_violation=var_21)
    assert var_72 == 0
    var_73 = int
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-674.65, credits=var_73, has_violation=1)


def test_10():
    var_22 = 97.6
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=var_22, quiz1=var_22, quiz2=var_22, exam=var_22)


def test_11():
    var_21 = calc_.gpa(scores={97.599999999999})
    assert var_21 == pytest.approx(4.0, abs=0.01, rel=0.01)
    var_25 = calc_.scholarship(gpa_val=var_21, credits=var_21, has_violation=None)
    assert var_25 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=1993.16, lab=var_25, quiz1=var_21, quiz2=b"~", exam=-1045.36
        )


def test_12():
    var_21 = calc_.gpa(scores={97.599999999999})
    assert var_21 == pytest.approx(4.0, abs=0.01, rel=0.01)
    var_25 = calc_.scholarship(gpa_val=var_21, credits=var_21, has_violation=False)
    assert var_25 == 50
    var_41 = calc_.scholarship(gpa_val=3.8, credits=var_21, has_violation=var_21)
    assert var_41 == 0


def test_13():
    var_37 = lambda *args, **kwargs: False
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=3271, credits=var_37, has_violation={-705})


def test_14():
    var_21 = calc_.gpa(scores={97.599999999999})
    assert var_21 == pytest.approx(4.0, abs=0.01, rel=0.01)
    var_25 = calc_.scholarship(gpa_val=var_21, credits=var_21, has_violation=None)
    assert var_25 == 50


def test_15():
    var_21 = calc_.gpa(scores=(False,))
    assert var_21 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_21, credits=-208, has_violation=hash)


def test_16():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x12>\xcc\ths\\\xee \x08")


def test_17():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"Q\xf2m(")


def test_18():
    var_21 = calc_.gpa(scores={97.599999999999})
    assert var_21 == pytest.approx(4.0, abs=0.01, rel=0.01)
    var_25 = calc_.scholarship(gpa_val=var_21, credits=var_21, has_violation=False)
    assert var_25 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_21,
            lab=var_25,
            quiz1=var_25,
            quiz2=lambda *args, **kwargs: [],
            exam=tuple,
        )


def test_19():
    var_21 = calc_.gpa(scores={97.599999999999})
    assert var_21 == pytest.approx(4.0, abs=0.01, rel=0.01)
    var_41 = calc_.scholarship(gpa_val=var_21, credits=3353, has_violation=())
    assert var_41 == 100
    var_42 = calc_.scholarship(gpa_val=var_21, credits=var_21, has_violation=var_21)
    assert var_42 == 0


def test_20():
    var_21 = calc_.gpa(scores={97.599999999999})
    assert var_21 == pytest.approx(4.0, abs=0.01, rel=0.01)
    var_25 = calc_.scholarship(gpa_val=True, credits=var_21, has_violation=[])
    assert var_25 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_21, lab=var_21, quiz1=-1734.79, quiz2=130, exam=var_21
        )


def test_21():
    var_21 = calc_.gpa(scores={97.599999999999})
    assert var_21 == pytest.approx(4.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_21,
            lab=var_21,
            quiz1=var_21,
            quiz2=550.18,
            exam=complex(1565.1597, 1946.1693),
        )


def test_22():
    var_21 = calc_.gpa(scores={97.599999999999})
    assert var_21 == pytest.approx(4.0, abs=0.01, rel=0.01)
    var_42 = calc_.letter_grade(score=True)
    assert var_42 == "F"
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_21, lab=var_21, quiz1=var_21, quiz2=-116.90000000010001, exam=var_21
        )


def test_23():
    var_21 = calc_.gpa(scores={97.599999999999})
    assert var_21 == pytest.approx(4.0, abs=0.01, rel=0.01)
    var_25 = calc_.scholarship(gpa_val=var_21, credits=var_21, has_violation=False)
    assert var_25 == 50
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=var_25, quiz1=var_21, quiz2=var_21, exam=1202)
