#!/usr/bin/env python3

r"""
    The Gamma Distribution.

    $p(x|\alpha) = \frac{1}{\Gamma(\alpha)}x^{\alpha-1}e^{-x}$

    Makes unbounded bets against huge things.
    Calibrates bets about tiny things using alpha.
"""

import numpy as np
import matplotlib.pyplot as plt

from scipy.stats import distributions
from scipy.stats.distributions import gamma

dists = {a : gamma(a) for a in (1/2, 1, 2, 4)}

xs_lin = np.linspace(0.0, 10.0, 10000)
xs_log = np.logspace(-5.0, +2.0, 10000)

fig, (ax1, ax2) = plt.subplots(nrows=2)
fig.subplots_adjust(
    top=0.88,
    bottom=0.095,
    left=0.11,
    right=0.9,
    hspace=0.3,
    wspace=0.2,
)

for a, dist in dists.items():
    ax1.plot(xs_log, dist.pdf(xs_log), label = f"$\\alpha = {a}$")
    ax2.plot(xs_lin, dist.pdf(xs_lin), label = f"$\\alpha = {a}$")

ax1.semilogx()
ax1.semilogy()
ax1.set_xlim(np.min(xs_log), np.max(xs_log))

ax2.semilogy()
ax2.set_xlim(np.min(xs_lin), np.max(xs_lin))

ax1.legend(loc='lower center')
ax2.legend(loc='lower center')

fig.suptitle(
    f"The Gamma Distribution: "
    r"$p(x|\alpha) = \frac{1}{\Gamma(\alpha)}x^{\alpha-1}e^{-x}$"
)

ax1.set_title(
    f"Makes unbounded bets against huge things.",
    fontsize=9,
)

ax2.set_title(
    f"Calibrates bets about tiny things using $\\alpha$.",
    fontsize=9,
)
plt.show()

