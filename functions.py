"""The functions a calculation can use, such as sqrt."""

import math


def square_root(x):
    if x < 0:
        raise ValueError("A negative number has no square root")
    return math.sqrt(x)


FUNCTIONS = {
    "sqrt": square_root,
    "abs": abs,
}
