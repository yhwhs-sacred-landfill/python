#!/usr/bin/python3

import numpy as np
from timeit import default_timer as timer
from numba import vectorize

@vectorize(['float32(float32, float32)'], target='cuda')
def pow_float32(a, b):
    return a ** b

@vectorize(['u1(u1, u1)'], target='cuda')
def pow(a, b):
    return a ** b

@vectorize(['u1(u1, u1)'], target='cuda')
def sub(a, b):
    return a - b

@vectorize(['u1(u1, u1)'], target='cuda')
def add(a, b):
    return a + b

@vectorize(['u1(u1, u1)'], target='cuda')
def dostuff(a, b):
    return (3 * a**3) + (2 * b**2) + (a * b) + 1

def main():
    vec_size = 1_000_000_000

    a = b = np.array(np.random.sample(vec_size), dtype=np.uint8)
    c = np.zeros(vec_size, dtype=np.uint8)
    #d = np.zeros(vec_size, dtype=np.uint8)
    #e = np.zeros(vec_size, dtype=np.uint8)

    print("Go!")
    start = timer()

    #c = pow(a, b)
    #d = sub(a, b)
    #e = add(a, b)

    c = dostuff(a, b)

    duration = timer() - start

    print(duration)

if __name__ == '__main__':
    main()
