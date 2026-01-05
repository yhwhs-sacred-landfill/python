#!/usr/bin/python3

import abc
from abc import ABC
from abc import ABCMeta

class A(metaclass=ABCMeta): pass
class B(metaclass=ABCMeta): pass

print('issubclass(A, B):', issubclass(A, B))
print('issubclass(B, A):', issubclass(B, A))

ABCMeta.register(A, B)
print('ABCMeta.register(A, B)')
print('issubclass(A, B):', issubclass(A, B))
print('issubclass(B, A):', issubclass(B, A))

