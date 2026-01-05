#!/usr/bin/env python3


class Meta(type, object):
    def __new__(meta, clsname, bases, clsdict):
        print(f'type.__new__({meta.__name__}, {clsname}, {bases}, {clsdict}')
        return type.__new__(meta, clsname, bases, clsdict)
    def __init__(cls, clsname, bases, clsdict):
        print(f'type.__init__({cls.__name__}, {clsname}, {bases}, {clsdict})')
        return type.__init__(cls, clsname, bases, clsdict)


class Class(metaclass=Meta):

    @classmethod
    def __init_subclass__(cls):
        print(f'Class.__init_subclass__({cls.__name__})')
        return None


class Sub(Class):
    pass

