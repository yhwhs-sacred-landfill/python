#!/usr/bin/env python3

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec

fig = plt.figure(tight_layout=True)
gs = gridspec.GridSpec(2, 1)

ax = fig.add_subplot(gs[0, :])
ax.plot(np.arange(0, 1e6, 1000))
ax.set_ylabel('YLabel0')
ax.set_xlabel('XLabel0')

ax = fig.add_subplot(gs[1, :])
xs = np.arange(1.0, 0.0, -0.01)
ys = 2000*xs + 200*np.sin(50*xs)
dates = [f'2019-01-{n}' for n in range(len(xs))]
ax.bar(dates, ys)
ax.set_ylabel('YLabel1')
ax.set_xlabel('XLabel1')
for tick in ax.get_xticklabels():
    tick.set_rotation(55)


def downsample(stuff, num_ticks=6):
    indices = np.linspace(0, len(stuff), num_ticks)
    indices = np.round(indices).astype(int)
    indices[-1] = np.min([indices[-1], len(stuff)-1])
    return [stuff[i] for i in indices]

# this works
ax.set_xticks(downsample(ax.get_xticks()))

# this works too
#locs, labels = plt.xticks()
#plt.xticks(downsample(locs), downsample(dates))

# same as fig.align_xlabels(); fig.align_ylabels()
fig.align_labels()



