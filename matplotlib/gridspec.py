#!/usr/bin/env python3

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec

fig = plt.figure(tight_layout=True)
gs = gridspec.GridSpec(2, 2)

ax = fig.add_subplot(gs[0, :])
ax.plot(np.arange(0, 1e6, 1000))
ax.set_ylabel('YLabel0')
ax.set_xlabel('XLabel0')

for n, sign in enumerate((+1, -1)):
    ax = fig.add_subplot(gs[1, n])
    xs = np.arange(1.0, 0.0, -0.01)
    ys = sign*2000*xs + 200*np.sin(50*xs)
    ax.plot(xs, ys)
    ax.set_ylabel('YLabel1 %d' % n)
    ax.set_xlabel('XLabel1 %d' % n)
    if i == 0:
        for tick in ax.get_xticklabels():
            tick.set_rotation(55)

# same as fig.align_xlabels(); fig.align_ylabels()
fig.align_labels()
plt.show()

