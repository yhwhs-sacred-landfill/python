#!/usr/bin/env python3

"""
    For some reason this only works in ipython
    and not if I run it directly.
"""

import math
import random
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt

fig = plt.figure()

x = np.arange(0, math.pi*2, 0.05)
y = np.sin(x)

left = 0.1
bottom = 0.1
width = 1 - 2*left
height = 1 - 2*bottom
ax = fig.add_axes([left, bottom, width, height]) # main axes

N = 1000

get_random_byte  = lambda: hex(random.randint(0, 255))[2:].zfill(2)
get_random_bytes = lambda n: ''.join(get_random_byte() for _ in range(n))
get_random_color = lambda: '#' + get_random_bytes(n=3)

for n in range(N):

    ax.cla()

    ax.set_xlabel('angle')
    ax.set_title('sine')

    ax.plot(x, y)

    ax.title.set_c('#2288aa')
    ax.title.set_backgroundcolor('#aabbcc')
    ax.title.set_fontsize(17)

    xmin, xmax = ax.xaxis.get_data_interval()
    xticks = np.round(np.linspace(xmin, xmax, 4)).astype(int)
    ax.set_xticks(xticks) # xticks == [0,2,4,6]
    labels = ['zero', 'two', 'four', 'six']
    if n % 30 == 0:
        np.random.shuffle(labels)
    ax.set_xticklabels(labels)
    ax.set_yticks([-1,0,1])

    line = ax.lines[0]
    line.set_color(get_random_color())

    if False:
        dx = 0.3*np.sin(30*(n/N))
        t = plt.Text(0.5 + dx, 0.5 - dx, 'Hello')
        t.set_fontsize(13)
        t.set_alpha(0.5 + np.random.uniform(-0.05, +0.05))
        t.set_backgroundcolor(get_random_color())
        ax.add_artist(t)


    num_points = 10
    xmin, xmax = ax.xaxis.get_data_interval()
    ymin, ymax = ax.yaxis.get_data_interval()
    if n % 10 == 0:
        xs = np.random.uniform(xmin, xmax, num_points)
        ys = np.random.uniform(ymin, ymax, num_points)
    ax.scatter(xs, ys, alpha=0.8, c=get_random_color())

    plt.pause(0.05)
    plt.show()

