#!/usr/bin/python3

import sys

x = 69
print("x's refcount is %s" % sys.getrefcount(x))
y = x
print("x's refcount is %s" % sys.getrefcount(x))
z = (x,x,y,y)
print("x's refcount is %s" % sys.getrefcount(x))
print("y's refcount is %s" % sys.getrefcount(y))
