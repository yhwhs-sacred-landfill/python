#!/usr/bin/env python

# Single and double underscores: private attributes and name mangling.
class Test:
    def __init__(self):
        self._a = "I am a"
        self.__b = "I am b"


t = Test()

try:    print("t._a == %s" % t._a)
except: print("t._a not found")

try:    print("t.__b == %s" % t.__b)
except: print("t.__b not found")

try:    print("t._Test__b == %s" % t._Test__b)
except: print("t._Test__b not found")

# t._a  is accessible because it is only hidden by convention
# t.__b isn't found because it no longer exists due to name mangling
# t.__b can be accessed using t._Test__b
# So we can access the hidden value by using instance._className__variable 
# instead of the variable original name
