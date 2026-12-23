# 🧮 Python Calculator (CLI)

[![Tests](https://github.com/siddharth0444/Python-Calculator/actions/workflows/tests.yml/badge.svg)](https://github.com/siddharth0444/Python-Calculator/actions/workflows/tests.yml)

My first Python project: a simple command-line calculator, made to practise Python fundamentals and the GitHub workflow.

## 🚀 Features

- Addition, subtraction, multiplication, division (with or without the remainder), remainder and powers
- Whole calculations with brackets, in the usual order: `2 * (3 + 4)`
- Roots and logarithms: `sqrt`, `cbrt`, `log` and `ln`
- Angles in degrees: `sin`, `cos`, `tan`, `asin`, `acos` and `atan`
- Rounding: `round`, `floor`, `ceil` and `abs`
- Factorials such as `5!`, and the constants `pi` and `e`
- The multiplication sign can be left out: `2(3 + 4)`, `2pi`. It still counts as ordinary multiplication, so `8 / 2(4)` is 16
- Whole and decimal numbers, with or without commas (`1,000,000` or `10,00,000`)
- `ans` reuses the previous result, `h` lists the calculations so far and `c` clears them
- Also accepts `x`, `·`, `÷`, `^`, `−` and `mod`
- Works in one line from the terminal, without any prompts
- `help` lists everything you can type
- Asks again after a typo, and explains results that don't exist, such as division by zero
- Keeps going until you type `q`, at any prompt

## ▶️ How to run

You need Python 3.10 or newer, because the program uses `match`. There is nothing to install.

```bash
git clone https://github.com/siddharth0444/Python-Calculator.git
cd Python-Calculator
python main.py
```

```text
Enter first number, or a whole calculation: 7.5
Enter second number: 3
Which operation do you want to perform?
  +  addition
  -  subtraction
  *  multiplication
  /  division
  // division without the remainder
  %  remainder
  ** power
Enter operation: *
7.5 * 3 = 22.5
Press Enter to calculate again, h for history, c to clear it, or q to quit: q
```

For a single calculation, put it after the command. Quote the operation, because the terminal gives `*` a meaning of its own:

```bash
python main.py 7.5 "*" 3
```

Or give it a whole calculation in quotes:

```bash
python main.py "sqrt(3^2 + 4^2)"
```

With `-` it reads one calculation per line, and `ans` is the last result:

```bash
printf '12 * 30\nans + 40\n' | python main.py -
```

## 📁 Files

| File | What it does |
| :-- | :-- |
| `main.py` | Asks for the calculation and prints the result |
| `expression.py` | Reads a whole calculation and works it out in the right order |
| `functions.py` | `sqrt`, `sin` and the other functions |
| `operations.py` | The basic operations, and how numbers are read and shown |

## 🧪 Tests

```bash
pip install pytest
pytest
```
