import pytest

from expression import CONSTANTS
from functions import FUNCTIONS
from main import (
    OPERATIONS,
    calculate,
    calculate_lines,
    calculate_once,
    format_number,
    main,
    parse_number,
    read_number,
    read_operation,
    run_calculation,
)


@pytest.mark.parametrize(
    "a, b, operation, expected",
    [
        (6, 3, "+", 9),
        (6, 3, "-", 3),
        (6, 3, "*", 18),
        (6, 3, "/", 2),
        (7, 3, "//", 2),
        (7, 3, "%", 1),
        (6, 3, "**", 216),
    ],
)
def test_calculate(a, b, operation, expected):
    assert calculate(a, b, operation) == expected


@pytest.mark.parametrize("operation", ["/", "//", "%"])
def test_division_by_zero_is_refused(operation):
    with pytest.raises(ValueError, match="Division by zero"):
        calculate(6, 0, operation)


def test_unknown_operation_is_refused():
    with pytest.raises(ValueError, match="Unknown operation"):
        calculate(6, 3, "?")


@pytest.mark.parametrize(
    "value, expected",
    [(9.0, "9"), (2.5, "2.5"), (0.1 + 0.2, "0.3"), (-4.0, "-4"), (-0.0, "0")],
)
def test_format_number(value, expected):
    assert format_number(value) == expected


def test_read_number_asks_until_it_gets_a_number(monkeypatch):
    answers = iter(["abc", "", "nan", "inf", "3.5"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(answers))
    assert read_number("Number: ") == 3.5


@pytest.mark.parametrize("a, b", [(0.0, -1.0), (-4.0, 0.5)])
def test_powers_without_a_real_result_are_refused(a, b):
    with pytest.raises(ValueError):
        calculate(a, b, "**")


@pytest.fixture
def type_in(monkeypatch):
    """Type the given answers into the calculator, one per prompt."""

    def start(*answers):
        remaining = iter(answers)
        monkeypatch.setattr("builtins.input", lambda prompt="": next(remaining))

    return start


@pytest.mark.parametrize(
    "answers, expected",
    [
        (("7.5", "3", "*"), "7.5 * 3 = 22.5"),
        (("1", "0", "/"), "Division by zero is not allowed"),
        (("10", "999", "**"), "The result is too large to show"),
        (("1e308", "10", "*"), "The result is too large to show"),
    ],
)
def test_run_calculation_prints_the_result_or_the_problem(type_in, capsys, answers, expected):
    type_in(*answers)
    run_calculation()
    assert expected in capsys.readouterr().out


@pytest.mark.parametrize("operation", OPERATIONS)
def test_every_operation_in_the_menu_works(operation):
    assert isinstance(calculate(6.0, 3.0, operation), float)


def test_read_operation_asks_until_it_gets_one_from_the_menu(type_in):
    type_in("", "plus", "***", " ** ")
    assert read_operation() == "**"


@pytest.mark.parametrize("typed, operation", [("x", "*"), ("X", "*"), ("×", "*"), ("÷", "/"), ("^", "**")])
def test_read_operation_accepts_other_symbols(type_in, typed, operation):
    type_in(typed)
    assert read_operation() == operation


@pytest.mark.parametrize("text, expected", [("1,00,000", 100000), ("1,234.5", 1234.5), (" -7 ", -7), ("−7", -7)])
def test_parse_number(text, expected):
    assert parse_number(text) == expected


@pytest.mark.parametrize("text", ["", ",", "abc", "nan", "inf", "1e999"])
def test_parse_number_refuses_anything_else(text):
    with pytest.raises(ValueError):
        parse_number(text)


def test_ans_is_the_previous_result(type_in):
    type_in("ans", "2", "*")
    assert run_calculation(21.0) == 42


def test_ans_is_refused_before_the_first_result(type_in, capsys):
    type_in("ans", "5")
    assert read_number("Number: ") == 5
    assert "no previous result" in capsys.readouterr().out


def test_a_failed_calculation_keeps_the_previous_result(type_in):
    type_in("1", "0", "/")
    assert run_calculation(21.0) == 21


def test_history_lists_the_calculations_in_order(type_in, capsys):
    type_in("1", "2", "+", "", "ans", "4", "*", "h", "q")
    main()
    assert capsys.readouterr().out.endswith("1 + 2 = 3\n3 * 4 = 12\n")


def test_history_leaves_out_failed_calculations(type_in, capsys):
    type_in("1", "0", "/", "h", "q")
    main()
    assert "No calculations yet" in capsys.readouterr().out


@pytest.mark.parametrize(
    "arguments, expected",
    [(["7.5", "x", "3"], "22.5"), (["-2", "^", "3"], "-8"), (["1,000", "/", "4"], "250"), (["2 * (3 + 4)"], "14")],
)
def test_calculate_once(arguments, expected):
    assert calculate_once(arguments) == expected


@pytest.mark.parametrize(
    "arguments, message",
    [
        (["1", "+"], "Usage"),
        (["1 + "], "not finished"),
        (["1", "/", "0"], "Division by zero"),
        (["1", "?", "2"], "Unknown operation"),
        (["10", "**", "999"], "too large"),
        (["1e308", "*", "10"], "too large"),
    ],
)
def test_calculate_once_explains_what_is_wrong(arguments, message):
    with pytest.raises(ValueError, match=message):
        calculate_once(arguments)


def test_a_whole_calculation_can_be_typed_at_the_first_prompt(type_in, capsys):
    type_in("2 * (3 + 4)", "", "ans / 7", "h", "q")
    main()
    out = capsys.readouterr().out
    assert out.count("2 * (3 + 4) = 14") == 2  # once as the result, once in the history
    assert out.count("ans / 7 = 2") == 2


def test_a_mistake_in_a_whole_calculation_keeps_the_previous_result(type_in, capsys):
    type_in("(1 + 2")
    assert run_calculation(21.0) == 21
    assert "not closed" in capsys.readouterr().out


def test_the_history_can_be_cleared(type_in, capsys):
    type_in("1 + 2", "c", "h", "q")
    main()
    assert capsys.readouterr().out.endswith("History cleared\nNo calculations yet\n")


def test_help_lists_every_operation_function_and_constant(type_in, capsys):
    type_in("help", "1 + 2")
    assert run_calculation() == 3
    words = capsys.readouterr().out.split()
    assert {*OPERATIONS, *FUNCTIONS, *CONSTANTS} <= set(words)
    assert calculate_once(["--help"]).split() == words[: words.index("result.") + 1]


@pytest.mark.parametrize("text", ["1,5", "1,2,3", "10,00", "1000,000", ",500"])
def test_misplaced_commas_are_refused(text):
    with pytest.raises(ValueError, match="Check the commas"):
        parse_number(text)


@pytest.mark.parametrize(
    "text, expected", [("10,00,000", 1e6), ("1,000,000", 1e6), ("-1,000.5", -1000.5), ("1,000e2", 1e5)]
)
def test_both_ways_of_grouping_digits_are_accepted(text, expected):
    assert parse_number(text) == expected


@pytest.mark.parametrize(
    "value, expected", [(12345678901234.0, "12345678901234"), (-1e14, "-100000000000000"), (1e20, "1e+20")]
)
def test_format_number_shows_every_digit_of_whole_numbers(value, expected):
    assert format_number(value) == expected


@pytest.mark.parametrize("answers", [("q",), ("1", " Q "), ("1", "2", "q")])
def test_q_quits_at_any_prompt(type_in, answers):
    type_in(*answers)
    main()


def test_the_history_works_at_the_first_prompt(type_in, capsys):
    type_in("1 + 2", "", "h", "c", "h", "q")
    main()
    assert capsys.readouterr().out.endswith("1 + 2 = 3\nHistory cleared\nNo calculations yet\n")


def test_calculate_lines_works_through_a_list(capsys):
    assert calculate_lines(["1 + 2\n", "\n", "ans * 4\n"])
    assert capsys.readouterr().out == "3\n12\n"


def test_calculate_lines_goes_on_after_a_mistake(capsys):
    assert not calculate_lines(["6 * 7", "1 / 0", "ans + 1"])
    out, err = capsys.readouterr()
    assert out == "42\n43\n"
    assert err == "Line 2: Division by zero is not allowed\n"
