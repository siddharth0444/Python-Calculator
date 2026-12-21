import pytest

from expression import tokenize


@pytest.mark.parametrize(
    "text, tokens",
    [
        ("2*(3+4)", ["2", "*", "(", "3", "+", "4", ")"]),
        ("7 // 2 ** 3", ["7", "//", "2", "**", "3"]),
        ("1,00,000 - .5", ["1,00,000", "-", ".5"]),
        ("1.5E+3 % 2", ["1.5e+3", "%", "2"]),
    ],
)
def test_tokenize(text, tokens):
    assert tokenize(text) == tokens


def test_tokenize_refuses_other_characters():
    with pytest.raises(ValueError, match="Unexpected character: \\$"):
        tokenize("2 + $3")
