#!/usr/bin/env python3

def squared(self):
    return self**2

def cubed(self):
    return self**3

class Number(float):
    pass

x = Number(4)

# add a method to all instances of a class
Number.cubed = cubed

# add a method to a specific instance of a class
x.squared = squared.__get__(x)

assert x.squared() == 16.0
assert x.cubed() == 64.0
