#!/usr/bin/python3

import abc
from abc import ABC
from abc import ABCMeta

import itertools

class YouWontFindSubclasses(ABCMeta):

    def __subclasscheck__(cls, subclass):
        print(f'[meta] __subclasscheck__({cls.__name__}, '
              f'{subclass.__name__})')
        return False

class A(metaclass = YouWontFindSubclasses):
    pass

class B(A):
    pass

a = A()
b = B()

for C, D in itertools.permutations('AB'):
    code = f'issubclass({C}, {D})'
    print(code, '=', eval(code))

