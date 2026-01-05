#!/usr/bin/python3

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

import gmpy2
from gmpy2 import mpfr

from scipy.stats import norm
from scipy.optimize import curve_fit

from collections import defaultdict


def monomial(x, a, w):
    return a*x**w

def binomial(x, a1, a2, w1, w2):
    return a1*x**w1 + a2*x**w2

def entropy_of_gaussian(mu, sigma, ctx):
    return (1/2)*ctx.log2(2 * np.pi * np.e * (sigma)**2)

xs = np.linspace(0, 10, 10000)
noise = np.random.normal(loc=0.0, scale=0.1, size=xs.shape)
y_trues = 3.1415*xs**(2.154321) + noise
#y_trues = 3.1415*xs**(2.154321)
#y_trues = 3*xs**(2) + 2*xs**(1)

model = monomial
#model = binomial
popt, pcov = curve_fit(model, xs, y_trues)

plot_data = defaultdict(list)


for num_bits in range(1, 7):

    with gmpy2.local_context(gmpy2.context(), precision=num_bits) as ctx:

        params = [mpfr(w) for w in popt]

        num_params = len(params)
        num_points = len(xs)

        y_preds_mpfr = [model(x, *params) for x in xs]
        y_preds = [float(y) for y in y_preds_mpfr]
        residuals = (y_preds - y_trues)
        residual_mean = np.mean(residuals)
        residual_std = np.std(residuals)
        dist = norm(residual_mean, residual_std)

        residual_range = np.max(residuals)-np.min(residuals)
        p = lambda x: dist.pdf(x)
        q = lambda x: 1/(residual_range)
        surprisals = [p(x)*np.log2(p(x)/q(x)) for x in residuals]

        L_H  = num_bits * num_params
        L_DH = np.sum(surprisals)
        #L_DH = num_points*entropy_of_gaussian(residual_mean, residual_std, ctx)
        L_tot = L_H + L_DH

        print(f"With {num_bits} bits per model parameter: L_H = {L_H}, L_DH = {L_DH}, L_tot = {L_tot}")
        plot_data['num_bits'].append(num_bits)
        plot_data['L_tot'].append(L_tot)
        plot_data['L_DH'].append(L_DH)
        plot_data['L_H'].append(L_H)

Xs = plot_data['num_bits']
Ys = plot_data['L_tot']
df = pd.DataFrame([Xs,Ys]).T
df.columns = ['num_bits', 'L_tot']
[optimal_bit_number] = df.set_index('num_bits').idxmin()
optimal_bit_number = int(optimal_bit_number)

with gmpy2.local_context(gmpy2.context(), precision=optimal_bit_number) as ctx:
    optimal_params = [float(param) for param in params]

fig, ax = plt.subplots()
fig.subplots_adjust(top=0.85)
plt.xlabel("Number of bits per parameter")
plt.ylabel("Description Length")
plt.plot(plot_data['num_bits'], plot_data['L_H'], label = 'L_H', alpha = 0.75)
plt.plot(plot_data['num_bits'], plot_data['L_DH'], label = 'L_DH', alpha = 0.75)
plt.plot(plot_data['num_bits'], plot_data['L_tot'], label = 'L_tot', alpha = 0.75)
plt.axvline(optimal_bit_number, color = 'k', alpha = 0.5, linestyle = '--')
plt.legend()
plt.suptitle(f"Second steps toward Real MDL™")
plt.title(
    f"MDL optimal bits per parameter: {optimal_bit_number}.\n"
    f"Optimal parameter values without MDL: {popt}\n"
    f"True Optimal parameter values at MDL optimal bit level: {optimal_params}",
    fontsize = 8,
)
plt.show()

