#!/usr/bin/python3

"""
    Monads
    ======

    "Monads are just monoids in the category of endofunctors
     bitch why you look confused keep up I mean seriously damn. 🕶️"
    -Saunders MacLane (1971).

    https://pypi.org/project/PyMonad
"""

import pymonad
from pymonad import Maybe, Just, Nothing # I sometimes feel this way about category theory.
from pymonad.Reader import curry         # I sometimes feel this way about food.


@curry
def add(x, y):
    return x + y


@curry
def mul(x, y):
    return x * y


@curry
def polynomial(x, y, z):
    return x*y + y*z + z*x


@curry
def head(lst):
    """Returns the first element of a list."""
    return lst[0]


@curry
def tail(lst):
    """Returns everything except the first element of a list."""
    return lst[1:]


"""
    Curried Functions and Partial Application
"""

add(7, 8)               # Calling 'add' normally returns 15 as expected.
add7 = add(7)           # Partial application: 'add7' is a function taking one argument.
assert add7(8) == 15    # Applying the final argument gives 15.
assert add7(400) == 407 # Get it?

# 'polynomial' can be applied in any of the following ways.
polynomial(1, 2, 3)   # Call the function normally.
polynomial(1, 2)(3)   # Partially applying two, then applying the last argument.
polynomial(1)(2, 3)   # Partially applying one, then applying the last two arguments.
polynomial(1)(2)(3)   # Partially applying one, partially applying again, then applying the last argument.



"""
    Function Composition
"""

# The '*' operator for curried functions denotes function composition.

second = head * tail    # 'tail' will be applied first, then its result passed to 'head'
second([1, 2, 3, 4])    # returns 2

comp = add(7) * mul(2)  # 'mul(2)' is evaluated first, and it's result passed to 'add(7)'
assert comp(4) == 15    # returns 15

# Composition order matters!
comp = mul(2) * add(7)
comp(4)                        # returns 22
