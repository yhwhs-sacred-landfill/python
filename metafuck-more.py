#!/usr/bin/python3

class Type(type):

    def __prepare__(name, bases, **kwargs):
        print("Type.__prepare__ (%s)" % (kwargs))
        return kwargs

    def __new__(cls, name, bases, dct, **kwargs):
        print("Type.__new__     (%s)" % (kwargs))
        return super().__new__(cls, name, bases, dct)

    def __init__(self, name, bases, dct, **kwargs):
        print("Type.__init__    (%s)" % (kwargs))
        self.__kwargs__ = kwargs
        super().__init__(name, bases, dct)
        self.__frozen__ = True

    def __call__(self, *args, **kwargs):
        print("Type.__call__    (%s)" % (kwargs))
        obj = self.__new__(self, *args, **kwargs)
        obj.__frozen__ = True
        obj.__setattr__ = None
        obj.__init__ = None
        obj.__new__  = None
        print(type(obj))
        print(obj)
        return obj

    def __getitem__(self, item):
            return self.__kwargs__.setdefault(item, "Yo mama")

    def __setattr__(self, attr, value):
        if hasattr(self, '__frozen__'):
            raise TypeError("This class is immutable, biatch!")
        else:
            super().__setattr__(attr, value)

    def __repr__(self):
        return "%s says: Hur dur I'm a class" % self.__name__

    __str__ = __repr__


class Object(metaclass = Type, waffle = True):

    print("Executing Object body")

print(Object)
print(Object['waffle'])
print(Object[5])

try:
    Object.cake = 'pie'
except TypeError:
    print("Whee!")

o = Object()
o.cake = 'pie'
