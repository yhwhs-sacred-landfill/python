#!/usr/bin/python3

import os
import sys
import pprint
import numpy as np
import pandas as pd
import multiprocessing as mp
import matplotlib.pyplot as plt

import tensorflow as tf
import tensorflow_probability as tfp

from scipy.stats import distributions

def conditional_excess(dist):

    def conditional_pdf(dist, x_gt):
        def pdf(x):
            return np.where(x < x_gt, 0.0, dist.pdf(x) / dist.sf(x_gt))
        return pdf


    def conditional_mean(observed_x):
        xs = np.linspace(0.0, 20.0, 100000)
        dx = np.diff(xs)[0]
        pdf_gt = conditional_pdf(dist, observed_x)
        cond_mean = np.sum(xs*pdf_gt(xs)*dx)
        return cond_mean


    conditional_means = {}
    conditional_excess = {}
    observed_xs = np.round(np.linspace(0.0, 10.0, 101), 2)
    for observed_x in observed_xs:
        conditional_means[observed_x] = conditional_mean(observed_x)
        conditional_excess[observed_x] = \
            conditional_means[observed_x] - observed_x
    return conditional_excess


# gamma: additional life expectancy decreases with age
dist_name = 'gaussian'
dist = getattr(distributions, 'norm')(loc=5.5, scale=0.3)
excess = conditional_excess(dist)
title = f"{dist_name} excess"
print(title)
pprint.pprint(excess)
xs, ys = zip(*list(excess.items()))
plt.plot(xs, ys)
plt.title(title)
print()

# erlang and gamma: additional life expectancy eventually constant with age
dist_name = 'erlang'
dist = getattr(distributions, dist_name)(a=1.0, loc=5.5, scale=0.3)
excess = conditional_excess(dist)
title = f"{dist_name} excess"
print(title)
pprint.pprint(excess)
xs, ys = zip(*list(excess.items()))
plt.plot(xs, ys)
plt.title(title)
print()

dist_name = 'gamma'
dist = getattr(distributions, dist_name)(a=1.0, loc=5.5, scale=0.3)
excess = conditional_excess(dist)
title = f"{dist_name} excess"
print(title)
pprint.pprint(excess)
xs, ys = zip(*list(excess.items()))
plt.plot(xs, ys)
plt.title(title)
print()

# pareto: additional life expectancy eventually increases with age
dist_name = 'pareto'
dist = getattr(distributions, dist_name)(b=3.0, loc=5.5, scale=0.3)
excess = conditional_excess(dist)
title = f"{dist_name} excess"
print(title)
pprint.pprint(excess)
xs, ys = zip(*list(excess.items()))
plt.plot(xs, ys)
plt.title(title)
print()


