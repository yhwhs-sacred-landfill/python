#!/usr/bin/env python3

import numpy as np
import matplotlib.pyplot as plt

samples = 3000
k_min = -10
k_max = +15
x_min = -1
x_max = +2
dx = 0.001
n = int(1/dx)
xs = np.linspace(x_min, x_max, n)
#dxs = dx * np.ones_like(xs)
dxs = ((x_max - x_min) / n) * np.ones_like(xs)

#function_space = 'ZEROTH_DERIVATIVE_UNIFORM' # should give 1/2 -> [DONE]
function_space = 'FIRST_DERIVATIVE_UNIFORM'  # should give 1/4 -> [DONE]
#function_space = 'SECOND_DERIVATIVE_UNIFORM' # should give 1/12 -> [DONE]

if function_space == 'SECOND_DERIVATIVE_UNIFORM':
    df2_dx2 = np.random.uniform(k_min, k_max, size = (samples, n))
    df_dx = (df2_dx2 * dxs).cumsum(axis = 1)
    fs = (df_dx * dxs).cumsum(axis = 1)

elif function_space == 'FIRST_DERIVATIVE_UNIFORM':
    # note: no contribution from b to df_dx_mean
    # *because of how we defined the function space*
    df_dx_mean = ((k_max + k_min) / 2)
    df_dx = np.random.normal(df_dx_mean, 10, size = (samples, n))

    #df_dx = np.random.uniform(k_min, k_max, size = (samples, n))

    fs = (df_dx * dxs).cumsum(axis = 1)

    # NOTE: The separation of fs and hs (the "heights") is fundamental here,
    # because the functional we're integrating may have contributions from
    # other terms that aren't under the control of the fs in the function
    # space we're integrating over. As a simple example, consider:

    # functional_integral{ Df \int_{0}^{1}{ f(x) + x dx} }
    # over the space of *fs* with derivatives in [0, 1]

    # The *inside of the functional* we're integrating over fs,
    # aka
    # the inside of \int_{0}^{1}{ f(x) + x dx }
    # aka
    # the term "f(x) + x dx"
    # is not necessarily in the space of functions we're integrating over
    # in the *functional integral* over the measure Df.

    # This is a simple distinction but it's easy to miss.

    # But it *has* to be this way.

    # It's exactly the inverse of how we use functional derivatives.

    # Or for that matter, partial derivatives. ;)

    b = -2.0
    hs = fs
    hs += b*xs

    f_mean = (df_dx_mean * dxs).cumsum()

    analytic_functional_integral = 0
    analytic_functional_integral += (f_mean * dxs).sum()
    analytic_functional_integral += (1/2)*b*(x_max**2 - x_min**2)

elif function_space == 'ZEROTH_DERIVATIVE_UNIFORM':
    fs = np.random.uniform(k_min, k_max, size = (samples, n))

    b = -2.0
    fs += b*xs

    f_mean = (k_max + k_min) / 2

    hs = fs

    #f_mean = 2.0
    #fs = np.random.normal(f_mean, 10, size = (samples, n))

    analytic_functional_integral = 0
    analytic_functional_integral += (f_mean * dxs).sum()
    analytic_functional_integral += (1/2)*b*(x_max**2 - x_min**2)
else:
    raise ValueError(f"What function space to use?")

#df_dx = np.where(df_dx > 0, df_dx, 0)
#df_dx = np.where(df_dx > k, k, df_dx)
#df_dx = k*np.ones((samples, n))

# TODO: Generalize this to other functionals of f,
# and make sure to account for the measure right.
integrals = (hs * dxs).sum(axis = 1)
estimated_functional_integral = integrals.mean()

[plt.plot(xs, h, alpha = 0.5) for h in hs]
plt.title(
    f"This functional integral should be {analytic_functional_integral}\n"
    f"Empirically, its estimate is: {estimated_functional_integral}."
)
plt.show()

#measures = dxs.sum(axis = 1)
#normalized_integrals = integrals / measures
#print(normalized_integrals.mean())

