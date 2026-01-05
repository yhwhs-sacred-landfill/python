#!/usr/bin/env python3

import os
import concurrent.futures
import _xxsubinterpreters as subinterpreters

source = """
def fib(n):
    if n < 2:
        return n
    return fib(n-1) + fib(n-2)

print(fib(n))
"""

interpreters = [subinterpreters.create(isolated=True) for i in range(os.cpu_count())]

with concurrent.futures.ThreadPoolExecutor(max_workers=len(interpreters)) as pool:
    print('before')
    futures = []
    for n, interpreter in enumerate(interpreters):
        pool.submit(subinterpreters.run_string, interpreter, source, {'n': 30+n})
    print('after')

