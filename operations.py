"""The arithmetic behind the calculator, and how numbers and operations are written."""

import math
import re

OPERATIONS = {
    "+": "addition",
    "-": "subtraction",
    "*": "multiplication",
    "/": "division",
    "//": "division without the remainder",
    "%": "remainder",
    "**": "power",
}

# Other ways people write the same operations
ALIASES = {"x": "*", "×": "*", "·": "*", "÷": "/", "^": "**", "−": "-", "mod": "%"}


# Commas between groups of digits, the Western way (1,000,000) or the Indian way (10,00,000)
GROUPED = re.compile(r"[-+]?\d{1,3}(,\d{2,3})*,\d{3}(\.\d*)?(e[-+]?\d+)?", re.IGNORECASE)


def apply(a, b, operation):
    """Return a and b combined by the operation, however large that is."""
    if b == 0 and operation in ("/", "//", "%"):
        raise ValueError("Division by zero is not allowed")
    match operation:
        case "+":
            return a + b
        case "-":
            return a - b
        case "*":
            return a * b
        case "/":
            return a / b
        case "//":
            return a // b
        case "%":
            return a % b
        case "**":
            if a == 0 and b < 0:
                raise ValueError("Zero cannot have a negative power")
            if a < 0 and b != int(b):
                raise ValueError("A negative number needs a whole-number power")
            return a**b
        case _:
            raise ValueError(f"Unknown operation: {operation}")


def calculate(a, b, operation):
    """Return the result of a and b, or raise ValueError if there isn't one."""
    try:
        result = apply(a, b, operation)
    except OverflowError:
        result = math.inf
    if math.isinf(result):
        raise ValueError("The result is too large to show")
    return result


def format_number(value):
    """Show 9.0 as 9, and hide rounding noise such as 0.30000000000000004."""
    # Whole numbers are exact up to here, so show every digit
    if abs(value) < 1e15 and value == int(value):
        return str(int(value))
    return f"{value + 0:.12g}"  # adding 0 turns -0.0 into 0.0


def parse_number(text):
    """Turn text into a number, or raise ValueError."""
    text = text.strip().replace("−", "-")
    if "," in text and not GROUPED.fullmatch(text):
        raise ValueError(f"Check the commas in {text}")
    number = float(text.replace(",", ""))
    if math.isinf(number) and any(character.isdigit() for character in text):
        raise ValueError(f"{text} is too large")
    # float() also accepts the words "nan" and "inf"
    if not math.isfinite(number):
        raise ValueError(f"Not a number: {text}")
    return number


def parse_operation(text):
    """Tidy up a typed operation, turning other symbols into the ones in the menu."""
    text = text.strip().lower()
    return ALIASES.get(text, text)
