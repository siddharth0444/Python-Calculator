import pytest

from expression import evaluate, tokenize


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


@pytest.mark.parametrize("text, expected", [("5", 5), ("1 + 2", 3), ("10 - 4 - 3", 3), ("1,000 + .5", 1000.5)])
def test_sums_run_from_left_to_right(text, expected):
    assert evaluate(text) == expected


@pytest.mark.parametrize(
    "text, message",
    [("", "not finished"), ("1 +", "not finished"), ("1 + )", "Expected a number"), ("1 2", "Did not expect 2")],
)
def test_evaluate_explains_what_is_wrong(text, message):
    with pytest.raises(ValueError, match=message):
        evaluate(text)
