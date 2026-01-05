#!/usr/bin/python3

# There are three main decorators that really form "part of the language"
# @classmethod
# @staticmethod
# @property

#################
### @property ###
#################

# @property is the pythonic answer to the problem of getters and setters. 
# A method decorated with @property becomes a getter, and this getter
# is *automatically called* when we access the attribute. Holy fuck.


# In the first example below, A.a is an read-only attribute. It is also documented: help(A) includes the docstring for attribute a taken from the getter method. Defining a as a property allows it to be a calculated on the fly, and has the side effect of making it read-only, because no setter is defined.

class C(object):

    @property
    def a(self):
        "an important attribute"
        return "a value"

C.a     # <property at 0x7f638a6568b8>
C.a()   # Error
C().a   # 'a value'

# To have a setter and a getter, two methods are required, obviously. Since Python 2.6 the following syntax is preferred:

class Square(object):
    def __init__(self, edge):
        self.edge = edge

    @property
    def area(self):
        return (self.edge)**2

    @area.setter
    def area(self, area):
        self.edge = (area)**(1/2)

s = Square(3)
print(s.edge)   # 3
s.edge = 4
print(s.edge)   # 4
print(s.area)   # 16 !!!

s.area = 9
print(s.edge)   # 3.0 !!!
