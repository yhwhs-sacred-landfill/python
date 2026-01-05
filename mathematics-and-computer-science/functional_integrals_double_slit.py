#!/usr/bin/env python3

import os
import numpy as np
import pandas as pd
import tensorflow as tf
import matplotlib.pyplot as plt
import multiprocessing as mp

from numpy import sin, cos, exp, sqrt


def example_simple():
    dy = 0.00001
    N = int(1/dy)
    ys = np.linspace(-50, 50, N)
    xa = 5
    xb = 3
    y1 = +10
    y2 = -10
    A = sqrt(xa**2 + y1**2) + sqrt(xb**2 + (ys - y1)**2)
    B = sqrt(xa**2 + y2**2) + sqrt(xb**2 + (ys - y2)**2)
    ps = 2 + 2*(cos(A)*cos(B) + sin(A)*sin(B))
    ps = ps / np.sum(ps)
    plt.plot(ys, ps)
    plt.show()


def action(x_intermediate, y_intermediate, x_final, ys):
    S = sqrt(x_intermediate**2 + y_intermediate**2) \
      + sqrt(x_final**2 + (ys - y_intermediate)**2)
    i = 1j
    return exp(i * S)


dy = 0.00001
N = int(1/dy)
ys = np.linspace(-100, 100, N)
xa = 5
xb = 5
actions = []

y1min = -5
y1max = +5

for y1 in np.linspace(y1min, y1max, 1000):
    #if -3 < y1 < 3:
    #    continue
    S = action(xa, y1, xb, ys)
    actions.append(S)

amplitude = np.vstack(actions).mean(axis = 0)
psi_squared = np.abs(amplitude)**2
ps = psi_squared / np.sum(psi_squared)
plt.plot(ps)

