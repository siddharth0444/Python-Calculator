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
