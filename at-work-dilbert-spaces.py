#!/usr/bin/python3

import os
import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

"""
    Dilbert Space. (noun).

    1. Like a Hilbert space, but more relevant to the
    tasks one encounters in the real world,
    specifically around the office.

    2. A class for manipulating numerical functions
    in a manner that preserves the algebra we expect,
    regardless of whether they're defined everywhere
    on the domain.

"""

class Function:

    """
        A class whose instances represent points in a Dilbert space.
    """

    def __init__(self, values):
        self.values = values

    def __add__(self, other, **kwargs):
        array = np.nansum([self.values, other.values], axis = 0)
        return self.__class__(array)

    def __sub__(self, other, **kwargs):
        array = np.nansum([self.values, -1*other.values], axis = 0)
        return self.__class__(array)

    def __mul__(self, other, **kwargs):
        array = np.nanprod([self.values, other.values], axis = 0)
        return self.__class__(array)

    def __truediv__(self, other, **kwargs):
        """ This should be called __div__, but python called it this. """
        array = np.nanprod([self.values, (other.values)**(-1)], axis = 0)
        return self.__class__(array)

    def __repr__(self):
        base_class_repr = repr(self.values)
        this_class_repr = base_class_repr.replace('array', '')
        this_class_name = self.__class__.__name__
        return f"{this_class_name}({this_class_repr})"

    def __eq__(self, other):
        """ Functions with equal values are equal. """
        return self.values == other.values


num_points = 1000
shape = (num_points,)

# Our "Domain."
x_min = -10.0
x_max = +10.0
xs = np.linspace(x_min, x_max, num_points)

# Simple functions on the domain: these functions are defined everywhere.
f_constant_6 = 6.0 * np.ones(shape = shape)
f_constant_8 = 8.0 * np.ones(shape = shape)

# Partial functions on the domain: these functions may be infinity or undefined.
f_undefined_everywhere = np.nan * xs
f_infinity_at_a_point = np.exp(1/((xs - 3)**2))
f_infinity_everywhere = np.inf * xs


def test_addition():

    f1 = Function(f_constant_6)
    f2 = Function(f_undefined_everywhere)
    f3 = Function(f_constant_8)

    result = (((f1 + f2) + f3) - f1)
    assert all(result == f2 + f3)

    result = ((((f1 + f2) + f3) - f2) - f1)
    assert all(result == f3)

    result = ((((f1 + f2) + f3) - f3) - f2)
    assert all(result == f1)


def test_multiplication():

    f1 = Function(f_constant_6)
    f2 = Function(f_undefined_everywhere)
    f3 = Function(f_constant_8)

    result = (f1 * f2 * f3)
    assert all(result == f1 * f3)

    result = ((((f1 * f2) * f3) * f2) / f3)
    assert all(result == f1)

    result = (((f1 / f2) * f3) * f2) / f1
    assert all(result == f3)


test_addition()
test_multiplication()

# Exercise for the reader:
# Decide on the right semantics for infinities.

