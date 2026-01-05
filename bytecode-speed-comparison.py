#!/usr/bin/env python3

import timeit

def getitem1(d, k, N):
    for n in range(N):
        d[k]

def getitem2(d, k, N):
    f = d.__getitem__
    for n in range(N):
        f(k)

def getitem3(d, k, n):
    f = d.get
    for n in range(n):
        f(k)

d = {'a': 42, 'b': 69, 'c': 100}
k = 'c'
N = 10000
t1 = timeit.timeit(f"getitem1(d, k, N)", globals=globals())
print(t1)
t2 = timeit.timeit(f"getitem2(d, k, N)", globals=globals())
print(t2)
t3 = timeit.timeit(f"getitem3(d, k, N)", globals=globals())
print(t3)
