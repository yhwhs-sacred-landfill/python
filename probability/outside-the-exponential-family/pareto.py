#!/usr/bin/python3

import os
import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from scipy.stats import distributions

from jlib import get_dow
from jlib import load_simple

df = get_dow()
ps = df.pct_change().dropna()

ps_min = ps.min()
ps_max = ps.max()
pos_ps = ps[ps >=0].dropna()
neg_ps = ps[ps < 0].dropna()

xs = np.linspace(ps_min, ps_max, 1000)

params_laplace = distributions.laplace.fit(ps)
dist_laplace = distributions.laplace(*params_laplace)
ys0 = dist_laplace.pdf(xs)

params_gauss = distributions.norm.fit(ps)
dist_gauss = distributions.norm(*params_gauss)
ys1 = dist_gauss.pdf(xs)

frac_days_positive = (ps>=0).mean().values[0]
frac_days_negative = (ps< 0).mean().values[0]

params_pareto_pos = distributions.pareto.fit(pos_ps.abs())
params_pareto_neg = distributions.pareto.fit(neg_ps.abs())
dist_pareto_pos = distributions.pareto(*params_pareto_pos)
dist_pareto_neg = distributions.pareto(*params_pareto_neg)


def two_sided_pareto(xs):

    ys = np.where(
        xs >= 0.00,
        frac_days_positive*dist_pareto_pos.pdf(xs),
        frac_days_negative*dist_pareto_neg.pdf(-xs),
    )

    return ys

    i = 1
    while True:
        x = xs[i]
        y = ys[i]
        if x > 0:
            break
        ys[i] = max(ys[i], ys[i-1])
        i += 1

    i = len(xs)-2
    while True:
        x = xs[i]
        y = ys[i]
        if x < 0:
            break
        ys[i] = max(ys[i], ys[i+1])
        i -= 1

    return ys

ys2 = two_sided_pareto(xs)

plt.ioff()
ax=plt.axes()
ps.plot(kind='hist', bins=300, ax=ax, density=True)
ax.plot(xs, ys0, label = 'laplace')
ax.plot(xs, ys1, label = 'gaussian')
ax.plot(xs, ys2, label = 'pareto')
#ax.semilogy()
plt.legend()
plt.show()

