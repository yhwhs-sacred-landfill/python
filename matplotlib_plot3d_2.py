#!/usr/bin/env python3

import numpy as np
import pandas as pd
import seaborn as sns
import tensorflow as tf

import matplotlib.cm as cm
import matplotlib.pyplot as plt

from mpl_toolkits import mplot3d
# Once this submodule is imported, a three-dimensional axes
# can be created by passing the keyword projection='3d' to
# any of the normal axes creation routines.


def glm_with_interactions(x, y):
    return 1 + x + y + x*y

x = np.linspace(-10, +10, 100)
y = np.linspace(-10, +10, 100)
X, Y = np.meshgrid(x, y)

Z = glm_with_interactions(X, Y)

fig = plt.figure()
ax = plt.axes(projection='3d')
ax.plot_surface(X, Y, Z, cmap = 'viridis', edgecolor = 'none', alpha = 0.5)
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_zlabel('z')
plt.show()

x = np.sort(np.random.uniform(-10, 10, size = 100))
plt.plot(x, x**2, 'o', alpha = 0.5)
plt.show()

