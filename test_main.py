import pytest

from main import calculate


@pytest.mark.parametrize(
    "a, b, operation, expected",
    [
        (6, 3, "+", 9),
        (6, 3, "-", 3),
        (6, 3, "*", 18),
        (6, 3, "/", 2),
    ],
)
def test_calculate(a, b, operation, expected):
    assert calculate(a, b, operation) == expected


def test_division_by_zero_is_refused():
    with pytest.raises(ValueError, match="Division by zero"):
        calculate(6, 0, "/")


def test_unknown_operation_is_refused():
    with pytest.raises(ValueError, match="Unknown operation"):
        calculate(6, 3, "?")
