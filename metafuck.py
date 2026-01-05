#!/usr/bin/python3

from collections import OrderedDict
OD = type('OD', (OrderedDict,), {})

names = lambda bases: tuple(x.__name__ for x in bases)

class Type(type):

    secret = 'beep beep boop'

    def __prepare__(name, bases, **kwargs):
        print("[m] In Type.__prepare__(%s, %s, %s)" % (name, names(bases), kwargs))
        namespace = OD(name = 'yo mama')
        print("[m] In Type.__prepare__, returning namespace: %s" % namespace)
        return namespace

    def __new__(cls, name, bases, dct, **kwargs):
        del dct['__module__']
        print("[m] In %s.__new__ (%s, %s, %s, %s)" % (cls.__name__, name, names(bases), dct, kwargs))
        dct.update(age = 69)
        return super().__new__(cls, name, bases, dct)

    def __init__(self, name, bases, dct, **kwargs):
        self.boop = 'beep'
        print("[m] In %s.__init__(%s, %s, %s, %s)" % (type(self).__name__, name, names(bases), dct, kwargs))
        super().__init__(name, bases, dct)


print("[o] READY TO CREATE CLASS")

class Object(list, order = True, metaclass = Type):

    print("[c] BEGIN EXEC'ING CLASS CODEBLOCK")

    print("[c] name:     %s" % name)
    print("[c] locals(): %s" % locals())

    one = 'One'
    two = 'Two'

    print("[c] FINISHED EXEC'ING CLASS CODEBLOCK")

print("[o] DONE CREATING CLASS")

print("[o] Object.age: %s" % Object.age)

print(vars(Object))
#print(Object().__class__.secret)
