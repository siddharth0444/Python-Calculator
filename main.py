import sys

from expression import CONSTANTS, evaluate, is_calculation
from functions import FUNCTIONS
from operations import OPERATIONS, calculate, format_number, parse_number, parse_operation


class Quit(Exception):
    """The user typed q instead of answering."""


def ask(prompt):
    """Return what the user types, or raise Quit if that is q."""
    text = input(prompt)
    if text.strip().lower() == "q":
        raise Quit
    return text


def understand_number(text, previous=None):
    """Return the number a reply stands for, or None after explaining the problem."""
    if text.strip().lower() == "ans":
        if previous is None:
            print("There is no previous result yet")
        return previous
    try:
        return parse_number(text)
    except ValueError:
        print("Please enter a number, such as 12 or 3.5")
        return None


def read_number(prompt, previous=None):
    """Ask until the user types a number, or ans for the previous result."""
    while (number := understand_number(ask(prompt), previous)) is None:
        pass
    return number


def read_operation():
    """Ask until the user types one of the operations in the menu."""
    while True:
        operation = parse_operation(ask("Enter operation: "))
        if operation in OPERATIONS:
            return operation
        print(f"Please enter one of: {'  '.join(OPERATIONS)}")


def run_expression(text, previous=None, history=None):
    """Print the result of a whole calculation. Return it, or the previous one if there isn't a new one."""
    try:
        result = evaluate(text, previous)
    except ValueError as error:
        print(error)
        return previous
    line = f"{text} = {format_number(result)}"
    print(line)
    if history is not None:
        history.append(line)
    return result


def run_calculation(previous=None, history=None):
    """Ask for two numbers and an operation, or a whole calculation, then print the result.

    Return the result, or the previous one if there isn't a new one.
    A finished calculation is also added to the history list, if there is one.
    """
    while True:
        text = ask("Enter first number, or a whole calculation: ")
        if text.strip().lower() == "help":
            print(HELP)
            continue
        if history is not None and use_history(text.strip().lower(), history):
            continue
        if is_calculation(text):
            return run_expression(text.strip(), previous, history)
        a = understand_number(text, previous)
        if a is not None:
            break
    b = read_number("Enter second number: ", previous)

    print("Which operation do you want to perform?")
    for symbol, name in OPERATIONS.items():
        print(f"  {symbol:2} {name}")
    operation = read_operation()

    try:
        result = calculate(a, b, operation)
        line = f"{format_number(a)} {operation} {format_number(b)} = {format_number(result)}"
        print(line)
        if history is not None:
            history.append(line)
        return result
    except ValueError as error:
        print(error)
    return previous


HELP = f"""Type a number, or a whole calculation such as 2 * (3 + 4).

Operations: {"  ".join(OPERATIONS)}  !
Functions:  {"  ".join(FUNCTIONS)}  (angles are in degrees)
Constants:  {"  ".join(CONSTANTS)}
h lists the calculations so far and c clears them.
q quits at any prompt.
ans is the previous result."""


def calculate_once(arguments):
    """Work out arguments such as ["7.5", "x", "3"] or ["2 * (3 + 4)"].

    Return the text to print, or raise ValueError.
    """
    if arguments in (["-h"], ["--help"]):
        return HELP
    if len(arguments) == 1:
        return format_number(evaluate(arguments[0]))
    if len(arguments) != 3:
        raise ValueError('Usage: python main.py NUMBER OPERATION NUMBER, or python main.py "CALCULATION"')
    a, operation, b = arguments
    return format_number(calculate(parse_number(a), parse_number(b), parse_operation(operation)))


def calculate_lines(lines):
    """Print the result of the calculation on each line. Return whether all of them worked.

    Empty lines are skipped, and ans stands for the last result.
    """
    previous = None
    worked = True
    for number, line in enumerate(lines, start=1):
        if not line.strip():
            continue
        try:
            previous = evaluate(line, previous)
            print(format_number(previous))
        except ValueError as error:
            print(f"Line {number}: {error}", file=sys.stderr)
            worked = False
    return worked


def use_history(choice, history):
    """Show the history for h, or clear it for c. Return whether the choice was one of these."""
    if choice == "h":
        print("\n".join(history) or "No calculations yet")
    elif choice == "c":
        history.clear()
        print("History cleared")
    else:
        return False
    return True


def read_next(history):
    """Ask what to do after a calculation. Return whether to do another one."""
    while True:
        choice = input("Press Enter to calculate again, h for history, c to clear it, or q to quit: ").strip().lower()
        if choice == "q":
            return False
        if not use_history(choice, history):
            return True


def main():
    result = None
    history = []
    try:
        while True:
            result = run_calculation(result, history)
            if not read_next(history):
                break
    except Quit:
        pass


if __name__ == "__main__":
    if sys.argv[1:] == ["-"]:
        sys.exit(0 if calculate_lines(sys.stdin) else 1)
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
