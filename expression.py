"""Work out a whole calculation typed on one line, such as 2 * (3 + 4)."""

import re

NUMBER = r"(?:\d[\d,]*\.?\d*|\.\d+)(?:e[+-]?\d+)?"
TOKEN = re.compile(rf"{NUMBER}|\*\*|//|[-+*/%()]")


def tokenize(text):
    """Split "2*(3+4)" into its numbers and symbols."""
    return TOKEN.findall(text.lower())
