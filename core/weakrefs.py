#!/usr/bin/python3

# Weak reference objects have no methods and no attributes besides
# ref.__callback__. A weak reference object allows the referent to be 
# obtained, if it still exists, by calling it.

import weakref, gc

class Object: pass
o = Object()
r = weakref.ref(o)
print("o is r() gives: %s" % (o is r()))
print("o is weakref.ref(o)() gives: %s\n" % (o is weakref.ref(o)()))

# Testing that a weak reference object is still live
# should be done using the expression "ref() is not None"

class C:
    def method(self):
        print("method called!")

c = C()
r = weakref.ref(c)
print("c is r() gives: %s" % (c is r()))

r = weakref.WeakMethod(c.method)
print("c.method == r() gives: %s" % (c.method == r()))
r()()   # same as calling c.method(), since r() = c.method

del c
print("r() is: %s" % r())
# Note: even though it is None, we can still "use" r()
