#!/usr/bin/env python3

import jax
import jax.numpy as np

xs = np.linspace(-10, +10, 100)
f = lambda x: x**2 + 7*x + 3
grad_f = jax.grad(f)
grad_f(0.0) # zomg, it's 7

from jax import jit
xs = np.linspace(-10, +10, 100)
def g(x):
    print(f"Entering g with arg {x}")
    return x**2 + 7*x + 3

h = jit(g)
grad_h = jax.grad(h)
grad_h(42.0) # zomg, it's 7

