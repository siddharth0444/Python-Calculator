# 🧮 Python Calculator (CLI)

[![Tests](https://github.com/siddharth0444/Python-Calculator/actions/workflows/tests.yml/badge.svg)](https://github.com/siddharth0444/Python-Calculator/actions/workflows/tests.yml)

My first Python project: a simple command-line calculator, made to practise Python fundamentals and the GitHub workflow.

## 🚀 Features

- Addition, subtraction, multiplication, division, remainder and powers
- Whole and decimal numbers
- Asks again after a typo, and explains results that don't exist, such as division by zero
- Keeps going until you quit

## ▶️ How to run

You need Python 3.10 or newer, because the program uses `match`. There is nothing to install.

```bash
git clone https://github.com/siddharth0444/Python-Calculator.git
cd Python-Calculator
python main.py
```

```text
Enter first number: 7.5
Enter second number: 3
Which operation do you want to perform?
  +  addition
  -  subtraction
  *  multiplication
  /  division
  %  remainder
  ** power
Enter operation: *
The result is: 22.5
Press Enter to calculate again, or q to quit: q
```

## 🧪 Tests

```bash
pip install pytest
pytest
```
