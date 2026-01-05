#!/usr/bin/python3

import os
import math
import random
import matplotlib.pyplot as plt

def iter_primes():
    path = "primes.txt"
    for line in open(path):
        prime = int(line.strip())
        yield prime

primes = list(iter_primes())

# Show primes give spirals.
xs = [p * math.cos(p) for p in primes]
ys = [p * math.sin(p) for p in primes]
plt.scatter(xs, ys, s = 1)
plt.title(f"Prime spirals in the first {len(primes)} primes.")
plt.show()

# Show random numbers don't give spirals.
num_ints = len(primes)
max_int = max(primes)
schprimes = sorted([random.randrange(1, max_int) for _ in range(num_ints)])
xs = [p * math.cos(p) for p in schprimes]
ys = [p * math.sin(p) for p in schprimes]
plt.scatter(xs, ys, s = 3)
plt.title(f"Schprime spirals in the first {len(schprimes)} schprimes.")
plt.show()

# Show random odd numbers in the same range *almost* give spirals.
num_ints = len(primes)
max_int = max(primes)
schprimes = sorted([2*random.randrange(1, max_int//2) + 1 for _ in range(num_ints)])
xs = [p * math.cos(p) for p in schprimes]
ys = [p * math.sin(p) for p in schprimes]
plt.scatter(xs, ys, s = 3)
plt.title(f"Schprime spirals in the first {len(schprimes)} schprimes.")
plt.show()

# Show random even "more odd" numbers give even more spirals... but not the funny prime type.
num_ints = len(primes)
max_int = max(primes)
schprimes = sorted([16*random.randrange(1, max_int//16) + 1 for _ in range(num_ints)])
xs = [p * math.cos(p) for p in schprimes]
ys = [p * math.sin(p) for p in schprimes]
plt.scatter(xs, ys, s = 3)
plt.title(f"Schprime spirals in the first {len(schprimes)} schprimes.")
plt.show()

