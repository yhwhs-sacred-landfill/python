#!/usr/bin/python3

import jlib
import numpy as np
import itertools

primes = list(jlib.primes())

terms = [1]

for n in range(1, 3):

    prefix_n = (-1)**n

    pre_tuples = [primes]*n
    n_tuples = list(itertools.product(*pre_tuples))
    term_n = 0
    n_tuples = sorted(n_tuples, key = lambda n_tuple: sum(n_tuple))
    for k, n_tuple in enumerate(n_tuples):
        prod = np.product(n_tuple)
        term_n += 1 / (prod)**2
        #if k > 1000:
        #    break

    terms.append(prefix_n * term_n)

#print(terms)
approx = sum(terms)
exact = 6 / (np.pi**2)
print(f"exact: {exact}")
print(f"approx: {approx}")

