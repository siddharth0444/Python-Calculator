"""The functions a calculation can use, such as sqrt."""

import math


def square_root(x):
    if x < 0:
        raise ValueError("A negative number has no square root")
    return math.sqrt(x)


def cube_root(x):
    root = abs(x) ** (1 / 3)
    # 64 ** (1 / 3) is 3.9999999999999996, so use the whole number when it is the exact root
    if round(root) ** 3 == abs(x):
        root = round(root)
    return math.copysign(root, x)


def logarithm(function):
    """Return the logarithm function with a clearer message for numbers it can't take."""

    def checked(x):
        if x <= 0:
            raise ValueError("Only numbers above zero have a logarithm")
        return function(x)

    return checked


def sine(degrees):
    # Rounding hides noise: math.sin gives 0.0000000000000001 for 180 degrees, not 0
    return round(math.sin(math.radians(degrees)), 15)


def cosine(degrees):
    return round(math.cos(math.radians(degrees)), 15)


def tangent(degrees):
    if cosine(degrees) == 0:
        raise ValueError(f"There is no tangent at {degrees:g} degrees")
    return sine(degrees) / cosine(degrees)


def inverse(function):
    """Return the inverse sine or cosine function, giving its angle in degrees."""

    def checked(x):
        if not -1 <= x <= 1:
            raise ValueError("Only numbers from -1 to 1 have an inverse sine or cosine")
        return round(math.degrees(function(x)), 12)

    return checked


def inverse_tangent(x):
    return round(math.degrees(math.atan(x)), 12)


def factorial(x):
    if x < 0 or x != int(x):
        raise ValueError("Only whole numbers from 0 up have a factorial")
    if x > 170:
        raise ValueError("The result is too large to show")
    return float(math.factorial(int(x)))


def round_to_whole(x):
    """Round halves away from zero, as taught at school. Python's round() turns 2.5 into 2."""
    size = abs(x)
    return math.copysign(math.floor(size) + (size % 1 >= 0.5), x)


FUNCTIONS = {
    "sqrt": square_root,
    "cbrt": cube_root,
    "abs": abs,
    "log": logarithm(math.log10),
    "ln": logarithm(math.log),
    "sin": sine,
    "cos": cosine,
    "tan": tangent,
    "asin": inverse(math.asin),
    "acos": inverse(math.acos),
    "atan": inverse_tangent,
    "round": round_to_whole,
    "floor": lambda x: float(math.floor(x)),
    "ceil": lambda x: float(math.ceil(x)),
}
