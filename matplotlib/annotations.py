#!/usr/bin/python3.6

import numpy as np
import matplotlib.pyplot as plt
from types import SimpleNamespace

fig = plt.figure()

# The weird 111 argument is of the form: add_subplot(nrows, ncols, plot_number)
ax = fig.add_subplot(111, polar=True)

# r goes from 0 to 1
r = np.arange(0, 1, 0.001)

# angle a is a linearly increasing function of r, and goes to 2 full rotations.
a = 2 * (2 * np.pi * r)

# plot the line. lw = 3 also works for the linewidth.
line, = ax.plot(a, r, color='#ff8888', linewidth = 3)

# index of the point to point at
ind = 400
dot = SimpleNamespace(r = r[ind], a = a[ind])

# plot the dot. ms also works.
ax.plot(dot.a, dot.r, 'o', alpha = 0.5, markersize = 10)

ax.annotate('This means the graph is gay',
            xy = (dot.a, dot.r),      # theta, radius
            xytext = (0.95, 0.05),    # fraction, fraction
            textcoords='figure fraction', # "offset points", "figure fraction", etc.
            arrowprops = dict(facecolor = '#8888ff', alpha = 0.8, shrink = 0.05),
            fontsize = 14,
            horizontalalignment = 'right', # alignment of the text
            verticalalignment = 'bottom',
            )

plt.subplots_adjust(left = 0.15, right = 0.85, bottom = 0.15, top = 0.85)

#__import__("IPython").embed()

plt.show()
