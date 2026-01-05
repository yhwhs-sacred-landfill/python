#!/usr/bin/python3 -B

# Run ./manipulated.py to see the lulz

# When we import manipulator, manipulator.py changes sys.modules
# such that when we import the name "haha" we get not a module, but a
# *function* that insults our mother when we call it.

# This shows that sys.modules can contain any mapping between names and
# objects, and when we import a name, python simply checks sys.modules
# to see if there is anything already in there under that name.
# If so, it returns that object.

import manipulator  # sys.modules now contains silliness

import haha
haha()              # haha is a function, not a module

# Calling this makes manipulator "deport" itself from sys.modules XD
manipulator.usefulfunction()

try:
    import manipulator as man
except ImportError as e:
    print("ImportError: You can never import manipulator again muahaha!")

import var
print(var)

import wtf
print([x**2 for x in wtf])

