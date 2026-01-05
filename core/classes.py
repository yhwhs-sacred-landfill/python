#!/usr/bin/env python2


# Empty classes act like C "structs"
class Employee:
    pass
john = Employee()
john.name = 'John Doe'
john.dept = 'Computer Lab'
john.salary = 1000
print john.name


# Classes don't need __init__
class ClassesDontNeedInit:
    def initializeManually(self, n):
        self.x = n**2
X = ClassesDontNeedInit()
X.initializeManually(7)
X.x


# Methods and attributes
class Bag:
    def __init__(self):
        self.data = []
    def add(self, x):
        self.data.append(x)
    def addtwice(self, x):
        self.add(x)
        self.add(x)
obj = Bag()
obj.add(1)
obj.add("2")
obj.add([3,"4"])
print obj.data
print obj.__class__
print obj.__dict__
print getattr(obj, 'data')


# Exceptions are classes too.
# This code prints B, C, and D
class B(Exception):
    pass
class C(B):
    pass
class D(C):
    pass
for cls in [B, C, D]:
    try:
        raise cls()
    except D:
        print("D")
    except C:
        print("C")
    except B:
        print("B")

