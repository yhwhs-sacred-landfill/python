# cython: language_level=3
from libc.stdio cimport printf
from libc.stdlib cimport abort, malloc, free
from cython.parallel import prange, parallel
from cpython.ref cimport PyObject
from cpython.ref cimport Py_INCREF, Py_DECREF

import sys


python_dict = {"abc": 123}
python_dict_refcount = sys.getrefcount(python_dict)


cdef owned_reference(object obj):
    refcount = sys.getrefcount(obj)
    print('Inside owned_reference: {refcount}'.format(refcount=refcount))
    return obj


cdef PyObject * borrowed_reference(PyObject * obj):
    refcount = obj.ob_refcnt
    print('Inside borrowed_reference: {refcount}'.format(refcount=refcount))
    return obj


cdef void loopy_c_parallel(long N, long steps=10) nogil:
    cdef long n = N // steps
    cdef long k
    for k in prange(1, N+1, nogil=True, schedule='guided'):
        if k % n == 0:
            printf("Finished step %li of %li.\n", k//n, steps)

cdef void loopy_c_serial(long N, long steps=10) nogil:
    cdef long n = N // steps
    cdef long k = 1
    while k < N+1:
        if k % n == 0:
            printf("Finished step %li of %li.\n", k//n, steps)
        k += 1

def loopy_python(N, steps=10):
    n = N // steps
    for k in range(1, N+1):
        if k % n == 0:
            print("Finished step %s of %d." % (k//n, steps))


cdef void func(int *buf, size_t size) nogil:
    cdef int i
    for i in prange(size, nogil=True):
        buf[i] -= 10000

cdef void thread_local():

    printf("Entering thread_local\n")

    cdef Py_ssize_t idx, i, n = 1000
    cdef int *local_buf
    cdef size_t size = 1000000

    with nogil, parallel():

        local_buf = <int *> malloc(sizeof(int) * size)
        if local_buf is NULL:
            abort()

        # populate our local buffer in a sequential loop
        for i in prange(size):
            local_buf[i] = i * 2

        # share the work using the thread-local buffer(s)
        for i in prange(n, schedule='guided'):
            func(local_buf, size)

        free(local_buf)

    printf("Leaving thread_local\n")


def main():

    print('Initial refcount: {refcount}'.format(refcount=python_dict_refcount))

    a=owned_reference(python_dict)
    b=borrowed_reference(<PyObject *>python_dict)

    c=owned_reference(python_dict)
    d=borrowed_reference(<PyObject *>python_dict)

    e=owned_reference(python_dict)
    f=borrowed_reference(<PyObject *>python_dict)

    for n in range(100):
        Py_INCREF(a)

    print('After 100 Py_INCREF calls, refcount is', sys.getrefcount(a))

    for n in range(100):
        Py_DECREF(a)

    print('After 100 Py_DECCREF calls, refcount is', sys.getrefcount(a))

    cdef long N = 100000000
    loopy_c_parallel(N, steps=10)
    loopy_c_serial(N, steps=10)
    loopy_python(N, steps=10)

    thread_local()
