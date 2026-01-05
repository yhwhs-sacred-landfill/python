#!/usr/bin/python3

import abc
from abc import ABC
from abc import ABCMeta

import itertools

class EveryoneIsAnInstance(ABCMeta):

    def __instancecheck__(cls, other):
        """
            This seems to be called only when the default
            isinstance check would normally answer False,
            but not when it would normally answer True.
        """
        print(f'[meta] __instancecheck__({cls.__name__}, '
              f'{other})')
        return True

class A(metaclass = EveryoneIsAnInstance):
    def __init__(self, name): self.name = name
    def __repr__(self): return f"{self.name}"

class B(A):
    pass

a = A('a')
b = B('b')

for c, C in itertools.product(['a', 'b'], ['A', 'B']):
    code = f'isinstance({c}, {C})'
    print(code, '=', eval(code), '\n')

