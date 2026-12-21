"""Work out a whole calculation typed on one line, such as 2 * (3 + 4)."""

import re

NUMBER = r"(?:\d[\d,]*\.?\d*|\.\d+)(?:e[+-]?\d+)?"
TOKEN = re.compile(rf"{NUMBER}|\*\*|//|[-+*/%()]")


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
        tokens.append(match.group())
        position = match.end()
    return tokens
