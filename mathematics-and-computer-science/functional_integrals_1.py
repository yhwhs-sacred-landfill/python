#!/usr/bin/python3

import numpy as np
import matplotlib.pyplot as plt

def empirical_functional_integral(f1s, m = 0, s = 1, T = 1, N = 10_000):

    xs = np.linspace(0, T, N)
    dx = np.diff(xs)[0]
    dxs = dx*np.ones_like(xs)

    assert len(xs) == N

    f0s = np.cumsum(f1s*dx, axis = 1)
    f0s_squared = f0s**2

    [plt.plot(xs, ys) for ys in f0s_squared[:100]]
    plt.show()

    #__import__('IPython').embed()

    # dt = (T/N) # works for normalspace
    # dt = (1/T) # works for uniformspace
    dt = (1/T)
    norms_squared = np.sum(f0s_squared * dt, axis = 1)
    empirical_functional_integral = np.mean(norms_squared)
    return empirical_functional_integral


def analytic_functional_integral_uniformspace(k, T):
    return (1/6)*(k**2)*T

def analytic_functional_integral_normalspace(m, s, T):
    return (1/2)*(m**2 + s**2)*T

# NOTE: np.sqrt(2*np.pi) is very close to 2.50

k = 3.0

m = 3.0 # something gets funny when m is nonzero. I think it has to do with the "Df" to "Df'" bit.
s = 5.0

T = 7.0
N = 10_000
num_functions = 10_000

f1s = np.random.uniform(low = -k, high = +k, size = (num_functions, N))
empirical_functional_integral_u = empirical_functional_integral(f1s, T = T)

f1s = np.random.normal(loc = m, scale = s, size = (num_functions, N))
empirical_functional_integral_n = empirical_functional_integral(f1s, T = T)

analytic_functional_integral_u = analytic_functional_integral_uniformspace(k = k, T = T)
analytic_functional_integral_n = analytic_functional_integral_normalspace(m = m, s = s, T = T)

print(f"uniformspace empirical_functional_integral is {empirical_functional_integral_u}")
print(f"uniformspace analytic_functional_integral is {analytic_functional_integral_u}")

print(f"normalspace empirical_functional_integral is {empirical_functional_integral_n}")
print(f"normalspace analytic_functional_integral is {analytic_functional_integral_n}")

