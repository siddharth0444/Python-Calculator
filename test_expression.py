import pytest

from expression import evaluate, is_calculation, tokenize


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


@pytest.mark.parametrize(
    "text, expected", [("2 + 3 * 4", 14), ("20 / 2 / 5", 2), ("7 // 2 + 7 % 2", 4), ("2 * 3 - 4 * 5", -14)]
)
def test_multiplication_and_division_come_before_sums(text, expected):
    assert evaluate(text) == expected


def test_division_by_zero_is_refused_inside_a_calculation():
    with pytest.raises(ValueError, match="Division by zero"):
        evaluate("1 + 2 / 0")


@pytest.mark.parametrize("text, expected", [("2 * (3 + 4)", 14), ("((5))", 5), ("(1 + 2) * (7 - (3 - 1))", 15)])
def test_brackets_come_first(text, expected):
    assert evaluate(text) == expected


@pytest.mark.parametrize(
    "text, message", [("(1 + 2", "not closed"), ("(1 2)", "closing bracket"), ("()", "Expected a number")]
)
def test_unmatched_brackets_are_explained(text, message):
    with pytest.raises(ValueError, match=message):
        evaluate(text)


@pytest.mark.parametrize("text, expected", [("-5 + 2", -3), ("3 * -2", -6), ("4 - -1", 5), ("-(2 + 3)", -5), ("+7", 7)])
def test_numbers_and_brackets_can_have_a_sign(text, expected):
    assert evaluate(text) == expected


@pytest.mark.parametrize(
    "text, expected",
    [("2 * 3 ** 2", 18), ("2 ** 3 ** 2", 512), ("2 ** -1", 0.5), ("-2 ** 2", -4), ("(-2) ** 2", 4)],
)
def test_powers_come_before_everything_but_brackets(text, expected):
    assert evaluate(text) == expected


@pytest.mark.parametrize(
    "text, expected",
    [("2x3", 6), ("2 X 3", 6), ("2 × 3", 6), ("9 ÷ 2", 4.5), ("2 ^ 3", 8), ("2 · 3", 6), ("5 − 2", 3), ("7 mod 4", 3)],
)
def test_other_symbols_work_inside_a_calculation(text, expected):
    assert evaluate(text) == expected


@pytest.mark.parametrize(
    "text",
    [
        "1 - 2 - 3 + 4",
        "2 + 3 * 4 - 5 / 2",
        "-3 ** 2 + (-3) ** 2",
        "2 ** 0.5 * 2 ** 0.5",
        "100 // 7 % 5 * 3",
        "-7 // 2 + -7 % 3",
        "((1 + 2) * (3 + 4)) ** 2 / 9",
        "8 / 4 / 2 * -1",
    ],
)
def test_the_order_of_operations_matches_python(text):
    assert evaluate(text) == pytest.approx(eval(text))


@pytest.mark.parametrize("text", ["(" * 50_000 + "1" + ")" * 50_000, "-" * 50_000 + "1"])
def test_very_deep_nesting_is_refused(text):
    with pytest.raises(ValueError, match="too many"):
        evaluate(text)


def test_pi_and_e_have_names():
    assert evaluate("2 * pi") == pytest.approx(6.283185307)
    assert evaluate("E ** 0 + e") == pytest.approx(3.718281828)


def test_unknown_names_are_refused():
    with pytest.raises(ValueError, match="Unknown name: tau"):
        evaluate("tau / 2")


@pytest.mark.parametrize("text, expected", [("sqrt(16)", 4), ("sqrt 9 + 1", 4), ("2 * sqrt(3 ** 2 + 4 ** 2)", 10)])
def test_square_roots(text, expected):
    assert evaluate(text) == expected


def test_the_square_root_of_a_negative_number_is_refused():
    with pytest.raises(ValueError, match="no square root"):
        evaluate("sqrt(-4)")


def test_abs_drops_the_sign():
    assert evaluate("abs(3 - 10) + abs(2)") == 9


def test_logarithms():
    assert evaluate("log(1000)") == pytest.approx(3)
    assert evaluate("ln(e ** 2)") == pytest.approx(2)


@pytest.mark.parametrize("text", ["log(0)", "ln(-1)"])
def test_logarithms_need_a_number_above_zero(text):
    with pytest.raises(ValueError, match="above zero"):
        evaluate(text)


@pytest.mark.parametrize(
    "text, expected", [("sin(30)", 0.5), ("sin(180)", 0), ("cos(60)", 0.5), ("cos(90)", 0), ("tan(45)", 1)]
)
def test_angles_are_in_degrees(text, expected):
    assert evaluate(text) == pytest.approx(expected, abs=1e-14)


@pytest.mark.parametrize("text", ["tan(90)", "tan(-270)"])
def test_a_right_angle_has_no_tangent(text):
    with pytest.raises(ValueError, match="no tangent"):
        evaluate(text)


@pytest.mark.parametrize("text, expected", [("5!", 120), ("0!", 1), ("3!!", 720), ("2 ^ 3!", 64), ("-3!", -6)])
def test_factorials(text, expected):
    assert evaluate(text) == expected


@pytest.mark.parametrize(
    "text, message", [("2.5!", "whole numbers"), ("(-1)!", "whole numbers"), ("171!", "too large")]
)
def test_factorials_that_do_not_exist_are_refused(text, message):
    with pytest.raises(ValueError, match=message):
        evaluate(text)


def test_a_misspelt_name_gets_a_suggestion():
    with pytest.raises(ValueError, match="Did you mean sqrt?"):
        evaluate("sqr(16)")


def test_ans_works_inside_a_calculation():
    assert evaluate("(ans + 1) * 2", 4) == 10


def test_ans_needs_a_previous_result():
    with pytest.raises(ValueError, match="no previous result"):
        evaluate("ans + 1")


@pytest.mark.parametrize("text", ["1 + 2", "sqrt(2)", "-(3)", "pi", "5!", "ans * 2"])
def test_is_calculation(text):
    assert is_calculation(text)


@pytest.mark.parametrize("text", ["5", "-5", "1,000", "ans", "abc", "", "$5", "nan"])
def test_numbers_and_typos_are_not_calculations(text):
    assert not is_calculation(text)


@pytest.mark.parametrize(
    "text, expected", [("asin(0.5)", 30), ("acos(0)", 90), ("atan(-1)", -45), ("asin(sin(20))", 20)]
)
def test_inverse_functions_give_degrees(text, expected):
    assert evaluate(text) == pytest.approx(expected)


@pytest.mark.parametrize("text", ["asin(2)", "acos(-1.5)"])
def test_inverse_functions_refuse_numbers_out_of_range(text):
    with pytest.raises(ValueError, match="from -1 to 1"):
        evaluate(text)


@pytest.mark.parametrize(
    "text, expected",
    [("round(2.5)", 3), ("round(-2.5)", -3), ("round(2.49)", 2), ("floor(-1.5)", -2), ("ceil(1.2)", 2), ("ceil(4)", 4)],
)
def test_rounding(text, expected):
    assert evaluate(text) == expected


@pytest.mark.parametrize("text, expected", [("cbrt(64)", 4), ("cbrt(-27)", -3), ("cbrt(0)", 0), ("cbrt(1000)", 10)])
def test_cube_roots_of_cubes_are_exact(text, expected):
    assert evaluate(text) == expected


def test_other_cube_roots():
    assert evaluate("cbrt(2) ** 3") == pytest.approx(2)


@pytest.mark.parametrize(
    "text, expected",
    [("2(3 + 4)", 14), ("(1 + 2)(3 + 4)", 21), ("2sqrt(9)", 6), ("2(3)^2", 18), ("1 + 2(3)", 7), ("8 / 2(4)", 16)],
)
def test_the_multiplication_sign_can_be_left_out(text, expected):
    assert evaluate(text) == expected


def test_a_number_can_stand_next_to_a_name():
    assert evaluate("2pi") == pytest.approx(6.283185307)
    assert evaluate("3ans", 5) == 15


def test_a_function_without_a_number_is_explained():
    with pytest.raises(ValueError, match="sqrt needs a number"):
        evaluate("2 + sqrt")


def test_a_number_that_is_too_large_is_explained():
    with pytest.raises(ValueError, match="1e400 is too large"):
        evaluate("1e400 + 1")
