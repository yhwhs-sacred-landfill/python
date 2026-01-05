#!/usr/bin/python3.6

import sys
import time
from functools import lru_cache

assert sys.getrecursionlimit() == 1000

sys.setrecursionlimit(10000000)

@lru_cache(maxsize = 4294967296)
def fib(n):
    return fib(n-1) + fib(n-2) if (n >= 2) else 1

fibs = [fib(n) for n in range(200000)]
print(fibs[-1])

