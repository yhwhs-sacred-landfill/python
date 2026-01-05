from libc.stdio cimport snprintf, printf
from libc.stdlib cimport calloc, malloc, free

cdef class _Bunny:

    cdef char *name
    cdef int age
    cdef char *_description

    def __init__(self, name, age):
        self.name = name
        self.age = age

    cpdef char *describe(self):
        self._description = <char *>malloc(256)
        snprintf(self._description, 256, b"Bunny(name=%s, age=%d)", self.name, self.age)
        return self._description

    def __repr__(self):
        return f"This bunny named {self.name.decode()} is {self.age} years old."

cpdef bunny(name, age):
    bunny = _Bunny(name, age)
    return bunny


cdef packed struct Spam:
    char *flavor
    char tons

cdef void spam_describe(Spam *s):
    printf('We have %d tons of %s flavored spam\n', s.tons, s.flavor)

cpdef void spam(int tons = 42, char *flavor = b'Spam'):
    cdef Spam *p = <Spam *> malloc(sizeof(Spam))
    p.tons = tons
    p.flavor = flavor
    spam_describe(p)
    free(p)
    return

def print_sizeof_spam():
    printf("sizeof(Spam) is %lu\n", sizeof(Spam))
