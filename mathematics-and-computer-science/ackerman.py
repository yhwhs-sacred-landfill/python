#!/usr/bin/python3

import sys
from functools import lru_cache

# make this a coroutine

# sys.setrecursionlimit(999999)

@lru_cache(maxsize = 1024)
def A(m, n):
    print(f"Ackermann called with m = {m}, n = {n}.")
    if (m == 0):
        return n + 1
    elif (m > 0) and (n == 0):
        return A(m - 1, 1)
    else:
        return A(m - 1, A(m, n - 1))

print(A(4, 4))

