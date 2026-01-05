#!/usr/bin/python3

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

import gmpy2
from gmpy2 import mpfr

from scipy.stats import norm
from scipy.optimize import curve_fit

from collections import defaultdict
from collections import namedtuple

Bitallocation = namedtuple(
    'Bitallocation',
    ['num_total_bits', 'num_exponent_bits', 'num_significand_bits', 'emax', 'emin']
)

def iter_all_bit_allocations(max_num_total_bits):
    for num_total_bits in range(1, max_num_total_bits+1):
        yield from iter_bit_allocations(num_total_bits)

def iter_bit_allocations(num_total_bits):
    for num_significand_bits in range(1, num_total_bits):
        num_exponent_bits = num_total_bits - num_significand_bits
        emax = 2**(num_exponent_bits-1)-1
        emin = -emax+1
        yield Bitallocation(
            num_total_bits,
            num_exponent_bits,
            num_significand_bits,
            emax,
            emin,
        )

def monomial(x, a, w):
    return a*x**w

def binomial(x, a1, a2, w1, w2):
    return a1*x**w1 + a2*x**w2

def entropy_of_gaussian(mu, sigma, prior_sigma):
    return (1/2)*np.log2(2 * np.pi * np.e * (prior_sigma/sigma)**2)

xs = np.linspace(0, 10, 1000)
#y_trues = 3.1415*xs**(2.154321)
y_trues = 3.1415*xs**(1.154321)
#y_trues_std = np.std(y_trues)
#noise = np.random.normal(loc=0.0, scale=0.1*np.mean(y_trues), size=xs.shape)
#y_trues = y_trues + noise
# plt.scatter(xs, y_trues, alpha=0.5, s=0.25)

model = monomial
popt, pcov = curve_fit(model, xs, y_trues)

plot_data = defaultdict(list)


for bitallocation in iter_all_bit_allocations(15):

    nsb = bitallocation.num_significand_bits
    neb = bitallocation.num_exponent_bits
    ntb = bitallocation.num_total_bits
    emax = bitallocation.emax
    emin = bitallocation.emin
    ctx = gmpy2.context()

    with gmpy2.local_context(ctx, precision=nsb, emin=emin, emax=emax) as ctx:

        params = [mpfr(w) for w in popt]

        num_params = len(params)
        num_points = len(xs)

        y_preds_mpfr = [model(x, *params) for x in xs]
        y_preds = [float(y) for y in y_preds_mpfr]
        residuals = (y_preds - y_trues)

        if any(r == float('inf') or r == float('-inf') for r in residuals):
            print(f"Infinite residuals.")
            continue
        elif any(r != r for r in residuals):
            print(f"Undefined residuals.")
            continue

        residual_mean = np.mean(residuals)
        residual_std = np.std(residuals)
        dist = norm(residual_mean, residual_std)

        # partition function
        Z = sum([dist.pdf(r) for r in residuals])

        #residual_range = np.max(y_trues)-np.min(y_trues)
        p = lambda x: dist.pdf(x)/Z
        #q = lambda x: 1/(residual_range)
        #dx = lambda x: 100*gmpy2.next_above(x) - x
        #surprisals = [p(x)*np.log2(p(x)/q(x)) for x in residuals]
        #rs = sorted(residuals)
        #cdf = [dist.cdf(x) for x in residuals]
        mpfr_residuals = [float(mpfr(r)) for r in residuals]
        surprisals = [-np.log2(p(x)) for x in mpfr_residuals]

        #if emin == -254:__import__('IPython').embed()

        L_H  = ntb * num_params
        L_DH = np.mean(surprisals)
        #L_DH = num_points*entropy_of_gaussian(residual_mean, residual_std, residual_range)
        L_tot = L_H + L_DH

        print(f"ntb = {ntb}, nsb = {nsb}, neb = {neb}: L_H = {L_H}, L_DH = {L_DH}, L_tot = {L_tot}")
        plot_data['ntb'].append(ntb)
        plot_data['neb'].append(neb)
        plot_data['nsb'].append(nsb)
        plot_data['emin'].append(emin)
        plot_data['emax'].append(emax)
        plot_data['L_tot'].append(L_tot)
        plot_data['L_DH'].append(L_DH)
        plot_data['L_H'].append(L_H)

df = pd.DataFrame(plot_data)

#df.groupby('ntb').mean().L_tot.plot()
#__import__('IPython').embed()
mdl_groups = df.groupby('ntb')['L_tot'].idxmin()

# IT LEARNS WEBER!!! All the bits for each group are concentrated in the exponent.
mdls = df.loc[mdl_groups]
print(mdls)

mdl = mdls.sort_values('L_tot').iloc[0]

optimal_nsb = int(mdl.nsb)
optimal_ntb = int(mdl.ntb)
optimal_neb = int(mdl.neb)
optimal_emin = int(mdl.emin)
optimal_emax = int(mdl.emax)

kwargs = dict(precision=optimal_nsb, emin=optimal_emin, emax=optimal_emax)

with gmpy2.local_context(gmpy2.context(), **kwargs) as ctx:
    optimal_params = [float(param) for param in params]

fig, ax = plt.subplots()
fig.subplots_adjust(top=0.85)
plt.xlabel("Number of bits per parameter")
plt.ylabel("Description Length")
plt.plot(df['ntb'], df['L_H'], label = 'L_H', alpha = 0.75)
plt.plot(df['ntb'], df['L_DH'], label = 'L_DH', alpha = 0.75)
plt.plot(df['ntb'], df['L_tot'], label = 'L_tot', alpha = 0.75)
plt.axvline(optimal_ntb, color = 'k', alpha = 0.5, linestyle = '--')
plt.legend()
plt.suptitle(f"Second steps toward Real MDL™")
plt.title(
    f"MDL optimal bits per parameter: {optimal_ntb} (nsb: {optimal_nsb}, neb: {optimal_neb}).\n"
    f"Optimal parameter values without MDL: {popt}\n"
    f"True Optimal parameter values at MDL optimal bit level: {optimal_params}",
    fontsize = 8,
)
plt.show()

