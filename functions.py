"""The functions a calculation can use, such as sqrt."""

import math


def square_root(x):
    if x < 0:
        raise ValueError("A negative number has no square root")
    return math.sqrt(x)


def logarithm(function):
    """Return the logarithm function with a clearer message for numbers it can't take."""

    def checked(x):
        if x <= 0:
            raise ValueError("Only numbers above zero have a logarithm")
        return function(x)

    return checked


FUNCTIONS = {
    "sqrt": square_root,
    "abs": abs,
    "log": logarithm(math.log10),
    "ln": logarithm(math.log),
}
