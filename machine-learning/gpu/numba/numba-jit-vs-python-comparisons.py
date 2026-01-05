#!/usr/bin/env python3

import time
import numba
import random

def monte_carlo_pi_python(nsamples):
    acc = 0
    for i in range(nsamples):
        x = random.random()
        y = random.random()
        if (x**2 + y**2) < 1.0:
            acc += 1
    return 4.0 * acc / nsamples

# Serial version
@numba.jit(nopython=True)
def monte_carlo_pi_serial(nsamples):
    acc = 0
    for i in range(nsamples):
        x = random.random()
        y = random.random()
        if (x**2 + y**2) < 1.0:
            acc += 1
    return 4.0 * acc / nsamples

# Parallel version
@numba.jit(nopython=True, parallel=True)
def monte_carlo_pi_parallel(nsamples):
    acc = 0
    # Only change is here
    for i in numba.prange(nsamples):
        x = random.random()
        y = random.random()
        if (x**2 + y**2) < 1.0:
            acc += 1
    return 4.0 * acc / nsamples


nsamples = 1_000_000_000

before = time.time()
monte_carlo_pi_python(nsamples)
after = time.time()
print(f"Serial python version took {after - before}s")

before = time.time()
monte_carlo_pi_serial(nsamples)
after = time.time()
print(f"Serial no-python version took {after - before}s")

before = time.time()
monte_carlo_pi_parallel(nsamples)
after = time.time()
print(f"Parallel no-python version took {after - before}s")
