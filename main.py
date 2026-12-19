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

    match operation:
        case "+":
            print(f"The result is: {a + b}")
        case "-":
            print(f"The result is: {a - b}")
        case "*":
            print(f"The result is: {a * b}")
        case "/":
            if b == 0:
                print("Division by zero is not allowed")
            else:
                print(f"The result is: {a / b}")
        case _:
            print(f"Unknown operation: {operation}")


if __name__ == "__main__":
    main()
