#!/usr/bin/env python

from functools import partial

def power(x,y):
    return x**y

squared = partial(power, y=2)
two2the = partial(power, 2)

print("squared(%s) = %s" % (5, squared(5)))
print("two2the(%s) = %s" % (5, two2the(5)))
