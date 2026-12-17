import pytest

from result import calculate_result


def test_student_pass():
    result = calculate_result([80, 70, 90])
    assert result["total"] == 240
    assert result["average"] == 80
    assert result["status"] == "Pass"


def test_student_fail():
    result = calculate_result([80, 35, 90])
    assert result["total"] == 205
    assert result["average"] == pytest.approx(68.333333)
    assert result["status"] == "Fail"


def test_zero_marks():
    result = calculate_result([0, 0, 0])
    assert result == {"total": 0, "average": 0, "status": "Fail"}


def test_invalid_number_of_subjects():
    with pytest.raises(ValueError, match="Exactly 3 subjects"):
        calculate_result([80, 70])


def test_invalid_marks():
    with pytest.raises(ValueError, match="between 0 and 100"):
        calculate_result([80, 120, 90])
