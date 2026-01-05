#!/usr/bin/python3

class 物(type):

    def __new__(cls, name, bases, dct, **kwargs):
        if kwargs.get('key', None) == 42:
            print('Praise Douglas Adams')
        return super().__new__(cls, name, bases, dct)

    def __init__(self, name, bases, dct, **kwargs):
        print(f'{self.__class__.__name__}: {kwargs}')
        super().__init__(name, bases, dct)

class A(metaclass = 物):
    def __init__(self):
        print('A')
        super().__init__()

class B(A, key = 43):
    def __init__(self):
        print('B')
        super().__init__()

class C(A, key = 42):
    def __init__(self):
        print('C')
        super().__init__()

class D(A):
    def __init__(self):
        print('D')
        super().__init__()

class E(D,C,B):
    def __init__(self):
        print('E')
        super().__init__()

class F(E,D,C):
    def __init__(self):
        print('F')
        super().__init__()

class G(F,E,D):
    def __init__(self):
        print('G')
        super().__init__()

class 曰(G,F,E):
    def __init__(self):
        print(self.__class__.__name__)
        super().__init__()

x = 曰()

