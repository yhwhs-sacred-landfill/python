#!/usr/bin/python3

import os
import sys
import numpy as np
import pandas as pd
import tensorflow as tf
import multiprocessing as mp
import matplotlib.pyplot as plt

# dy/dx = tanh(x)
# Convex function with bounded slopes. A sort of Lipschitz parabola.
# Analytic solution: y(x) = ln(cosh(x)) + y(0)
xmin, xmax = -10.0, +10.0
xpoints = 1000
x = np.linspace(xmin, xmax, xpoints)
dx = x[1]-x[0]
max_slope = 0.5
scale = 1.0
y0 = 1.0
dy = max_slope*np.tanh(x/scale)*dx
y = y0 + np.cumsum(dy)
plt.plot(x, y)

