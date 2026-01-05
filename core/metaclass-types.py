#!/usr/bin/python3

class MetaClass(type):
    pass

class Class(metaclass=MetaClass):
    pass

c = Class()

print(type(c).__name__)
print(type(Class).__name__)
print(type(MetaClass).__name__)
print(type(type).__name__)
