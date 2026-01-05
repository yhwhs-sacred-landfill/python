#!/usr/bin/python3

from cython import nogil
from cython.parallel import prange

from libc.stdio cimport printf


cpdef long cpu_bound_task() nogil:

    cdef long i
    cdef long n = 10_000_000_000
    cdef long total = 0

    with nogil:

        for i in prange(n):
            total += i**3 + i**2 + i

    printf("total is %ld\n", total)

    return total

