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
        case _:
            raise ValueError(f"Unknown operation: {operation}")


def main():
    try:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
    except ValueError:
        print("Please enter whole numbers only")
        return

    print("Which operation do you want to perform?")
    print("  +  addition")
    print("  -  subtraction")
    print("  *  multiplication")
    print("  /  division")
    operation = input("Enter operation: ")

    try:
        print(f"The result is: {calculate(a, b, operation)}")
    except ValueError as error:
        print(error)


if __name__ == "__main__":
    main()
