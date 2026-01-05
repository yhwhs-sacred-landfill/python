#!/usr/bin/python3

import numpy as np
import matplotlib.pyplot as plt

import gmpy2
from gmpy2 import mpfr

def do_computation(x):
    x = mpfr(x)
    return gmpy2.sqrt(x)

xs = list(range(0, 100))

for num_bits in range(1, 100):
    with gmpy2.local_context(gmpy2.context(), precision=num_bits) as ctx:
        ys = np.array([do_computation(x) for x in xs])
        kwargs = {'label': f"bits: {num_bits}"} if (num_bits % 8) == 0 else {}
        plt.plot(xs, ys, **kwargs)
        print(f"At {num_bits} precision, sqrt(2) ==", do_computation(mpfr(2.0)))

plt.title(f"First steps toward Real MDL™")
plt.legend()
plt.show()
