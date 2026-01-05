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

fig = plt.figure(figsize = (8, 10), dpi = 150)
ax = plt.axes(projection = '3d')
assert ax.figure == fig
assert plt.gcf() == fig
assert plt.gca() == ax

ts = np.linspace(-1, +1, 1000)
xs = np.cos(2*np.pi*ts)
ys = np.sin(2*np.pi*ts)
zs = ts

xdata = xs + np.random.normal(loc = 0, scale = 0.2, size = xs.shape)
ydata = ys + np.random.normal(loc = 0, scale = 0.2, size = ys.shape)
zdata = zs

ax.plot3D(xs, ys, zs, color = 'black')
ax.scatter3D(xdata, ydata, zdata, c = zs, cmap = 'RdBu')
ax.set_title('3D Plots')
ax.set_xlabel('cos')
ax.set_ylabel('sin')
plt.show()
