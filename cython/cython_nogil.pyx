#!/usr/bin/env python3

from cython import nogil
from cython.parallel import prange

cdef inline long do_main() nogil:
    cdef long i
    cdef long n = 10000000
    cdef long sum = 0

    for i in prange(n, nogil = True):
        sum += i**3 + 2*i**2 - 2*i + 3

    return sum

def main():

    with nogil:
        sum = do_main()

    print(sum)
