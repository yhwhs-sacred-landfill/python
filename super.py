#!/usr/bin/env python3

"""
    Everything you ever wanted to know about super
    (but didn't know you wanted to know)
    ((but you do))
"""
def printsuper(s):
    print('__class__', s.__class__)
    print('__self__', s.__self__)
    print('__self_class__', s.__self_class__)
    print('__thisclass__', s.__thisclass__)


class A(int):

    @classmethod
    def cm(cls, pair=None):
        s = super() if pair is None else super(*pair)
        print('In A')
        printsuper(s)
        return s

    @staticmethod
    def sm(pair=None):
        s = super() if pair is None else super(*pair)
        print('In A')
        printsuper(s)
        return s

    def im(self, pair=None):
        s = super() if pair is None else super(*pair)
        print('In A')
        printsuper(s)
        return s

class B(A):

    @classmethod
    def cm(cls, pair=None):
        s = super() if pair is None else super(*pair)
        print('In B')
        printsuper(s)
        S = s.cm(pair=pair)
        return (s, S)

    @staticmethod
    def sm(pair=None):
        s = super() if pair is None else super(*pair)
        print('In B')
        printsuper(s)
        S = s.sm(pair=pair)
        return (s, S)

    def im(self, pair=None):
        s = super() if pair is None else super(*pair)
        print('In B')
        printsuper(s)
        S = s.im(pair=pair)
        return (s, S)

a = A()
b = B()
