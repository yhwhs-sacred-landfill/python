#!/usr/bin/env python3

__all__ = [
    'bits',
    'nonzero_bits',
    'num_nonzero_bits',
]

import numba
import numpy as np

@numba.jit(nopython=True, parallel=True)
def bits(n):
    """ Turn an integer into an array of bits. """
    num_bits = int(np.floor(1 + np.log2(n)))
    bits = np.zeros(shape=(num_bits,), dtype=np.uint8)
    for i in range(num_bits):
        bits[i] = n & 1
        n >>= 1
    return bits

@numba.jit(nopython=True, parallel=True)
def nonzero_bits(n):
    """ Turn an integer into an array of the nonzero bits. """
    num_bits = int(np.floor(1 + np.log2(n)))
    nzbits = []
    for i in range(num_bits):
        if n & 1:
            nzbits.append(i)
        n >>= 1
    return np.array(nzbits)

@numba.jit(nopython=True, parallel=True)
def num_nonzero_bits(n: int):
    """ Get the number of nonzero bits in an integer. """
    bits = 0
    while n:
        bits += n & 1
        n >>= 1
    return bits

