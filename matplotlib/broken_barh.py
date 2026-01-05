#!/usr/bin/env python3

"""
===========
Broken Barh
===========

Make a "broken" horizontal bar plot, i.e., one with gaps
"""

import matplotlib as mpl
import matplotlib.pyplot as plt

import random

get_random_style = lambda: random.choice(mpl.style.available)
mpl.style.use(get_random_style())

fig, ax = plt.subplots()

dx = 1
ax.broken_barh([(110, 30), (150, 10)], (5, 10), facecolors='tab:blue')
ax.broken_barh([(10, 50), (100, 20), (130, 10)], (20, 10),
               facecolors=('tab:orange', 'tab:green', 'tab:red'))

ax.set_xlim(0, 200)
ax.set_ylim(0, 35)
ax.set_xlabel('seconds since start')
ax.set_yticks([10, 25])
ax.set_yticklabels(['Bill', 'Jim'])
ax.grid(True)
ax.annotate(
    'race interrupted',
    xy = (60+dx, 25), # The point to annotate
    xytext=(0.80, 0.95),
    textcoords='axes fraction',
    arrowprops = {'facecolor':'black', 'shrink':0.05},
    fontsize=16,
    horizontalalignment='right',
    verticalalignment='top',
    alpha=0.8,
)

plt.show()
