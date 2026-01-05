#!/usr/bin/python3

import os
import sys
import numpy as np
import pandas as pd
import multiprocessing as mp
import matplotlib.pyplot as plt

def method_one():

    dx = 0.00001
    N = int(1/dx)
    x_min = 0
    x_max = 1
    xs = np.linspace(x_min + dx, x_max + dx, N)
    fs = np.exp(-1/xs) * (1/xs)

    euler_sum = np.exp(1) * np.sum(fs * dx)

def make_series_more_convergent(series, n = 100):
    euler_sum = 0
    euler_terms = []

    for n in range(0, n):
        nth_diffs = np.diff(series, n)
        first_nth_diff = nth_diffs[0]
        euler_term = (-1)**(n) / (2**(n+1)) * nth_first_diff
        euler_terms.append(euler_term)
        euler_sum += euler_term
        series = nth_diffs

    return euler_terms


def method_two():

    n = 100

    series0 = np.array([(-1)**n * np.math.factorial(n) for n in range(n)])
    series = series0

    for iteration in range(10):

        series = make_series_more_convergent(series, n)

    plt.plot(np.cumsum(series))

