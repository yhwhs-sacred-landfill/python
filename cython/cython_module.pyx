import time
from libc.stdio  cimport printf
from libc.stdlib cimport malloc, free
from libc.string cimport memcpy, strlen


cdef int big_malloc():

    cdef long size = 20_000_000_000
    cdef char *p = <char *>malloc(size)
    cdef char *q = p
    cdef long i = 0

    printf("Allocated memory block of size %ld\n", size)

    for i in range(size):
        q[i] = 65 + (i % 26)

    printf("Freeing memory block\n")
    free(p)
    return 0


def main():

    cdef int i = 0

    cdef char *s = "abcdefghij"

    cdef char *p = <char *> malloc(100_000)

    cdef char *q = p

    for i in range(10_000):
        memcpy(q, s, 10)
        q += 10
        printf("q is %p\n", q)

    p[100_000] = '\0'

    printf("%s\n", p)

    free(p)

    big_malloc()

    return 0
