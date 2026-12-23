"""Work out a whole calculation typed on one line, such as 2 * (3 + 4)."""

import difflib
import math
import re

from functions import FUNCTIONS, factorial
from operations import ALIASES, calculate, parse_number

NUMBER = r"(?:\d[\d,]*\.?\d*|\.\d+)(?:e[+-]?\d+)?"
TOKEN = re.compile(rf"{NUMBER}|[a-z]+|\*\*|//|[-+*/%()^×·÷−!]")

CONSTANTS = {"pi": math.pi, "e": math.e}


def tokenize(text):
    """Split "2*(3+4)" into its numbers and symbols, or raise ValueError."""
    text = text.strip().lower()
    tokens = []
    position = 0
    while position < len(text):
        if text[position].isspace():
            position += 1
            continue
        match = TOKEN.match(text, position)
        if not match:
            raise ValueError(f"Unexpected character: {text[position]}")
        tokens.append(ALIASES.get(match.group(), match.group()))
        position = match.end()
    return tokens


class Parser:
    """Works through the tokens from left to right.

    Each method handles the operations that go together, and leaves the ones that
    come first in a calculation to the method below it.
    """

    def __init__(self, tokens, previous=None):
        self.tokens = tokens
        self.previous = previous
        self.position = 0

    def peek(self):
        """Return the next token without moving past it, or None at the end."""
        return self.tokens[self.position] if self.position < len(self.tokens) else None

    def take(self):
        """Return the next token and move past it."""
        token = self.peek()
        if token is None:
            raise ValueError("The calculation is not finished")
        self.position += 1
        return token

    def sum(self):
        result = self.product()
        while self.peek() in ("+", "-"):
            operation = self.take()
            result = calculate(result, self.product(), operation)
        return result

    def product(self):
        result = self.signed()
        while True:
            token = self.peek()
            if token in ("*", "/", "//", "%"):
                self.take()
                result = calculate(result, self.signed(), token)
            elif token is not None and (token == "(" or token.isalpha()):
                # Nothing in between means multiplication: 2(3 + 4), 2pi
                result = calculate(result, self.power(), "*")
            else:
                return result

    def signed(self):
        if self.peek() == "-":
            self.take()
            return -self.signed()
        if self.peek() == "+":
            self.take()
            return self.signed()
        return self.power()

    def power(self):
        base = self.factorial()
        if self.peek() == "**":
            self.take()
            # The power may have a sign or a power of its own: 2 ** -1, 2 ** 3 ** 2
            return calculate(base, self.signed(), "**")
        return base

    def factorial(self):
        result = self.value()
        while self.peek() == "!":
            self.take()
            result = factorial(result)
        return result

    def value(self):
        token = self.take()
        if token[0].isdigit() or token[0] == ".":
            return parse_number(token)
        if token == "ans":
            if self.previous is None:
                raise ValueError("There is no previous result yet")
            return self.previous
        if token in CONSTANTS:
            return CONSTANTS[token]
        if token in FUNCTIONS:
            if self.peek() is None:
                raise ValueError(f"{token} needs a number, such as {token}(1)")
            return FUNCTIONS[token](self.value())
        if token.isalpha():
            close = difflib.get_close_matches(token, [*CONSTANTS, *FUNCTIONS], n=1)
            raise ValueError(f"Unknown name: {token}" + (f". Did you mean {close[0]}?" if close else ""))
        if token == "(":
            result = self.sum()
            if self.peek() is None:
                raise ValueError("A bracket is not closed")
            if self.take() != ")":
                raise ValueError("Expected an operation or a closing bracket")
            return result
        raise ValueError(f"Expected a number, not {token}")


def evaluate(text, previous=None):
    """Return the result of a whole calculation, or raise ValueError.

    In the text, ans stands for the previous result.
    """
    parser = Parser(tokenize(text), previous)
    try:
        result = parser.sum()
    except RecursionError:
        raise ValueError("There are too many brackets or signs inside each other") from None
    if parser.peek() is not None:
        raise ValueError(f"Did not expect {parser.peek()} there")
    return result


def is_calculation(text):
    """Tell a calculation, such as 1 + 2 or pi, from a plain number or a typo."""
    try:
        parse_number(text)
        return False
    except ValueError:
        pass
    try:
        tokens = tokenize(text)
    except ValueError:
        return False
    return len(tokens) > 1 or tokens[:1] in [[name] for name in CONSTANTS]
