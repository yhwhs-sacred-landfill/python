#!/usr/bin/env python3

"""
    cupy is a drop-in replacement for numpy
    that runs on cuda enabled gpus.
"""

import cupy as cp

a = cp.random.normal(size=(1000, 1000))
while True:
    a @= a

