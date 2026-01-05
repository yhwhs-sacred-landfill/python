#!/usr/bin/python3

import os
import sys
import numpy as np
import multiprocessing as mp
import matplotlib.pyplot as plt

from functools import partial
from scipy.optimize import curve_fit

def linear_data(num_points, slope, intercept, noise):
    xs = np.linspace(0.0, 10.0, num_points)
    ys = slope*xs + intercept
    es = np.random.normal(loc = 0.0, scale = noise, size=xs.shape)
    #es = np.random.uniform(-noise/2, +noise/2, size=xs.shape)
    columns = [xs, ys+es]
    columns = [c.reshape((-1, 1)) for c in columns]
    return np.concatenate(columns, axis=1)

data = linear_data(num_points=20, slope=0.25, intercept=2, noise=0.2)
xs = data[:,0]
ys = data[:,1]
# plt.scatter(xs, ys, alpha=0.5)

# How do we capture the intuition that this data "is" linear,
# while simultaneously capturing the intuition that it "is not" quadratic?

ys = np.round(ys, 2)
#plt.scatter(xs, ys, alpha=0.5)

def line(x, a, b):
    return b*x + a

def quad(x, a, b, c):
    return c*(x**2) + b*x + a

def sext(x, a, b, c, d, e, f, g):
    return g*(x**6) + f*(x**5) + e*(x**4) + d*(x**3) + c*(x**2) + b*x + a

popt_line, pcov_line = curve_fit(line, xs, ys)
popt_quad, pcov_quad = curve_fit(quad, xs, ys)

line_params = dict(zip('ab', popt_line))
quad_params = dict(zip('abc', popt_quad))

best_line = partial(line, **line_params)
best_quad = partial(quad, **quad_params)

line_ys = best_line(xs)
quad_ys = best_quad(xs)
plt.scatter(xs, ys, color = 'r', alpha = 0.5, label = 'raw data')
plt.plot(xs, line_ys, color = 'b', label = 'linear')
plt.plot(xs, quad_ys, color = 'g', label = 'quadratic')
plt.legend()
plt.show()

line_es = ys - line_ys
quad_es = ys - quad_ys

# Now we need to capture the entropy of the residuals somehow. How?
import scipy.stats
from scipy.stats import distributions

def _empirical_relative_entropy(data):

    max_val = max(data)
    min_val = min(data)
    num_points = len(data)
    mean_val = np.mean(data)
    std_val = np.std(data)
    xs = np.linspace(min_val, max_val, len(data))

    dist_norm = distributions.norm(loc=mean_val, scale=std_val)
    dist_unif = distributions.uniform(loc=min_val, scale=max_val-min_val)

    dist_norm_pdf = dist_norm.pdf(xs)
    dist_unif_pdf = dist_unif.pdf(xs)

    plt.plot(xs, dist_norm_pdf)
    plt.plot(xs, dist_unif_pdf)
    plt.hist(data, density=True, bins = 100)

    # DKL
    Q = dist_unif.pdf
    P = dist_norm.pdf

    ere = np.mean(np.log2(P(data)/Q(data)))
    #print(empirical_relative_entropy)
    return ere

def empirical_relative_entropy(P, Q, data):
    """ If this is positive, P is better than Q for the data. """
    ere = np.mean(np.log2(P(data)/Q(data)))
    return ere

def compute_uniform_compression_factor(residual_data, original_data):

    # this gives almost exactly
    # np.log2(big_interval_width/little_interval_width)

    min_val = np.min(residual_data)
    max_val = np.max(residual_data)
    unif_loc = min_val
    unif_scale = max_val - min_val
    P = distributions.uniform(loc = unif_loc, scale = unif_scale)

    min_val = np.min([*residual_data, *original_data])
    max_val = np.max([*residual_data, *original_data])
    unif_loc = min_val
    unif_scale = max_val - min_val
    Q = distributions.uniform(loc = unif_loc, scale = unif_scale)

    ere = empirical_relative_entropy(P.pdf, Q.pdf, residual_data)

    return ere

ere_line = compute_uniform_compression_factor(
    residual_data = line_es,
    original_data = ys,
)

ere_quad = compute_uniform_compression_factor(
    residual_data = quad_es,
    original_data = ys,
)

ere_line + 2
ere_quad + 3

def represent(x, eps):
    logx   = np.log2(x)
    log1p  = np.log2(1 + eps)
    n = int(round(logx/log1p))
    return (1+eps)**n

