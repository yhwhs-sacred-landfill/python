#!/usr/bin/env python3

__import__('pyximport').install()

import time
import python_module
import cython_module

def main():

    # cython version
    before = time.time()
    result = cython_module.pythagorean_triples(1000)
    after = time.time()
    cy_duration = after - before
    print(f"cython version took {cy_duration:.02f}s")

    # python version
    before = time.time()
    result = python_module.pythagorean_triples(1000)
    after = time.time()
    py_duration = after - before
    print(f"python version took {py_duration:.02f}s")

    ratio = py_duration / cy_duration
    print(f"cython version was {ratio:.02f} times faster than python")

main()
