#!/usr/bin/env python3

import sys

"""
    I stumbled on this feature in the Python C-API documentation.
    Had never heard about it before that.

    From: https://docs.python.org/3/c-api/object.html


    int PyObject_IsInstance(PyObject *inst, PyObject *cls)
    Return 1 if inst is an instance of the class cls or a subclass of cls, or 0 if not.
    On error, returns -1 and sets an exception.

    If cls is a tuple, the check will be done against every entry in cls.
    The result will be 1 when at least one of the checks returns 1, otherwise it will be 0.

    If cls has a __instancecheck__() method, it will be called to determine the subclass
    status as described in PEP 3119. Otherwise, inst is an instance of cls if its class is a
    subclass of cls.

    An instance inst can override what is considered its class by having a __class__ attribute.

    An object cls can override if it is considered a class, and what its base classes are,
    by having a __bases__ attribute (which must be a tuple of base classes).
"""

class MetaPretender(type):

    def __instancecheck__(cls, other):
        othername = getattr(other, '__name__', other)
        print(f'meta __instancecheck__: isinstance({othername}, {cls.__name__})')
        return True

    def __subclasscheck__(cls, other):
        othername = getattr(other, '__name__', other)
        print(f'meta __subclasscheck__: issubclass({othername}, {cls.__name__})')
        return True

    @property
    def __bases__(cls):
        print(f"meta __bases__: issubclass({cls}, ???)")
        return (int,)

    @property
    def __class2__(cls):
        # This is some fucking black magic right here...
        frame = sys._getframe(1)
        names = frame.f_code.co_names
        for a, b in zip(names[:-1], names[+1:]):
            if a == 'isinstance':
                guess_string = b
                break
        guess = eval(guess_string)
        print(f"meta __class__: isinstance({cls}, guess={guess}")
        return guess

    @property
    def __class__(cls):
        print(f"meta __class__: isinstance({cls}, ???)")
        return int


class Pretender(metaclass=MetaPretender):

    def __instancecheck__(self, other):
        othername = getattr(other, '__name__', other)
        print(f'inst __instancecheck__: isinstance({othername}, {self})')
        return True

    def __subclasscheck__(self, other):
        othername = getattr(other, '__name__', other)
        print(f'inst __subclasscheck__: issubclass({other}, {self})')
        return True

    @property
    def __bases__(self):
        print(f"inst __bases__: issubclass({self}, ???)")
        return (int,)

    @property
    def __class__(self):
        print(f"inst __class__: isinstance({self}, ???)")
        return int

pretender = Pretender()

# we can get all these using the metaclass
assert isinstance(int, Pretender)
assert isinstance(int, pretender)
assert isinstance(42, Pretender)
assert isinstance(42, pretender)

assert issubclass(int, Pretender)
assert issubclass(int, pretender)
assert issubclass(42, Pretender)
assert issubclass(42, pretender)


assert isinstance(Pretender, int)
assert isinstance(pretender, int)
#assert isinstance(Pretender, 42)
#assert isinstance(pretender, 42)

#assert issubclass(Pretender, int)
assert issubclass(pretender, int)
#assert issubclass(Pretender, 42)
#assert issubclass(pretender, 42)

