#!/usr/bin/python2
from __future__ import print_function
import helloworld

# Returns a string
print("%s\n" % helloworld.hello())


# Returns None, but prints things
helloworld.yammer(10, "boop")
print()


# Returns a tuple
print(helloworld.addsub(5, 3))
print()


# Returns a dict
print(helloworld.dicty())
print()


# Using the kwargs of a C extension works the same as usual :D
helloworld.kwds(3)
helloworld.kwds(4, action = "boop")
helloworld.kwds(5, action = "borp", type="Babylonian cupcake")
helloworld.kwds(6, type="Babylonian cupcake", action = "beep")
helloworld.kwds(7, type="cuntbird", action="bloop", state="fucking dead")
