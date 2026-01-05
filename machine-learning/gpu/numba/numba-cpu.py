#!/usr/bin/python3

import numpy as np
from timeit import default_timer as timer


def pow(a, b, c):
    for i in range(a.size):
         c[i] = a[i] ** b[i]

def sub(a, b, c):
    for i in range(a.size):
         c[i] = a[i] - b[i]

def add(a, b, c):
    for i in range(a.size):
         c[i] = a[i] + b[i]

def dostuff(a, b, c):
    return (3 * a**3) + (2 * b**2) + (a * b) + 1


def main():
    vec_size = 1_000_000_000

    a = b = np.array(np.random.sample(vec_size), dtype=np.uint8)
    c = np.zeros(vec_size, dtype=np.uint8)
    d = np.zeros(vec_size, dtype=np.uint8)
    e = np.zeros(vec_size, dtype=np.uint8)

    print("Go!")
    start = timer()

    pow(a, b, c)

    sub(a, b, d)

    add(a, b, e)

    duration = timer() - start

    print(duration)

if __name__ == '__main__':
    main()
