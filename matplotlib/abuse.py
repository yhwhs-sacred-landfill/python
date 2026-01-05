#!/usr/bin/env python3

import random
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt

def figure_add_axes():

    ### figures
    fig = plt.figure()

    for n, dx in enumerate(np.linspace(0.0, 0.40, 7)):
        # The dimensions [left, bottom, width, height] of the new axes.
        left_border   = 0.0 + dx
        right_border  = 0.0 + dx
        top_border    = 0.0 + dx
        bottom_border = 0.0 + dx
        width  = 1.0 - left_border - right_border
        height = 1.0 - top_border - bottom_border

        ax = fig.add_axes([left_border, right_border, width, height])
        xs = np.linspace(-10.0, +10.0, 1000)
        ys = xs*(np.sin(xs) + np.cos(2*xs))
        ax.plot(xs, ys, alpha=0.5)

        #xs = [x*random.choice((+1, -1)) for x in np.random.uniform(8.0, 10.0, 100)]
        #ys = np.random.uniform(-10.0, 10.0, 100)
        #ax.scatter(xs, ys, alpha=0.5, c='g')

        #xs = np.random.uniform(-10.0, 10.0, 100)
        #ys = [y*random.choice((+1, -1)) for y in np.random.uniform(8.0, 10.0, 100)]
        xs = np.random.uniform(-12.0, 12.0, n*1000)
        ys = np.random.uniform(-12.0, 12.0, n*1000)
        ax.scatter(xs, ys, alpha=0.3, c='g')

    plt.show()

figure_add_axes()
