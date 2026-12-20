import math
import sys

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
ALIASES = {"x": "*", "×": "*", "÷": "/", "^": "**"}


def calculate(a, b, operation):
    """Return the result of a and b, or raise ValueError if there isn't one."""
    match operation:
        case "+":
            return a + b
        case "-":
            return a - b
        case "*":
            return a * b
        case "/":
            if b == 0:
                raise ValueError("Division by zero is not allowed")
            return a / b
        case "//":
            if b == 0:
                raise ValueError("Division by zero is not allowed")
            return a // b
        case "%":
            if b == 0:
                raise ValueError("Division by zero is not allowed")
            return a % b
        case "**":
            if a == 0 and b < 0:
                raise ValueError("Zero cannot have a negative power")
            if a < 0 and b != int(b):
                raise ValueError("A negative number needs a whole-number power")
            return a**b
        case _:
            raise ValueError(f"Unknown operation: {operation}")


def format_number(value):
    """Show 9.0 as 9, and hide rounding noise such as 0.30000000000000004."""
    return f"{value + 0:.12g}"  # adding 0 turns -0.0 into 0.0


def parse_number(text):
    """Turn text into a number, or raise ValueError."""
    number = float(text.replace(",", ""))
    # float() also accepts the words "nan" and "inf"
    if not math.isfinite(number):
        raise ValueError(f"Not a number: {text}")
    return number


def read_number(prompt, previous=None):
    """Ask until the user types a number, or ans for the previous result."""
    while True:
        text = input(prompt)
        if text.strip().lower() == "ans":
            if previous is not None:
                return previous
            print("There is no previous result yet")
            continue
        try:
            return parse_number(text)
        except ValueError:
            print("Please enter a number, such as 12 or 3.5")


def parse_operation(text):
    """Tidy up a typed operation, turning other symbols into the ones in the menu."""
    text = text.strip().lower()
    return ALIASES.get(text, text)


def read_operation():
    """Ask until the user types one of the operations in the menu."""
    while True:
        operation = parse_operation(input("Enter operation: "))
        if operation in OPERATIONS:
            return operation
        print(f"Please enter one of: {'  '.join(OPERATIONS)}")


def run_calculation(previous=None, history=None):
    """Ask for two numbers and an operation, then print the result.

    Return the result, or the previous one if there isn't a new one.
    A finished calculation is also added to the history list, if there is one.
    """
    a = read_number("Enter first number: ", previous)
    b = read_number("Enter second number: ", previous)

    print("Which operation do you want to perform?")
    for symbol, name in OPERATIONS.items():
        print(f"  {symbol:2} {name}")
    operation = read_operation()

    try:
        result = calculate(a, b, operation)
        if math.isinf(result):
            raise OverflowError
        line = f"{format_number(a)} {operation} {format_number(b)} = {format_number(result)}"
        print(line)
        if history is not None:
            history.append(line)
        return result
    except ValueError as error:
        print(error)
    except OverflowError:
        print("The result is too large to show")
    return previous


def calculate_once(arguments):
    """Work out arguments such as ["7.5", "x", "3"]. Return the text to print, or raise ValueError."""
    if len(arguments) != 3:
        raise ValueError("Usage: python main.py NUMBER OPERATION NUMBER")
    a, operation, b = arguments
    try:
        result = calculate(parse_number(a), parse_number(b), parse_operation(operation))
    except OverflowError:
        result = math.inf
    if math.isinf(result):
        raise ValueError("The result is too large to show")
    return format_number(result)


def main():
    result = None
    history = []
    while True:
        result = run_calculation(result, history)
        while (choice := input("Press Enter to calculate again, h for history, or q to quit: ").strip().lower()) == "h":
            print("\n".join(history) or "No calculations yet")
        if choice == "q":
            break


if __name__ == "__main__":
    if len(sys.argv) > 1:
        try:
            print(calculate_once(sys.argv[1:]))
        except ValueError as error:
            sys.exit(str(error))  # prints to stderr and ends with status 1
        sys.exit()
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
