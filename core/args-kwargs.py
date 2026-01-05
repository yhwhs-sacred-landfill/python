#!/usr/bin/env python2

# SUMMARY
# (1) *args expands lists & tuples
# (2) **kwargs expands dictionaries
# (3) We can use this to define functions with a variables number of arguments

# For our first examples, recall this function:
# np.random.normal(loc = 0.0, scale = 1.0, size = None)
import numpy as np

# *args does tuple expansion
x = [7,1,5]
np.random.normal(*x)

# **kwargs does dict expansion
d = {'loc':666.0, 'scale':2.0, 'size':4}
np.random.normal(**d)

# The *args syntax lets us define functions with a variable number of arguments
def variable_number_of_args(farg, *args):
    print "formal arg:", farg
    for arg in args:
        print "another arg:", arg
variable_number_of_args(1, "two", 3)

# **kwargs does dictionary expansion
def variable_number_of_kwargs(farg, **kwargs):
    print "formal arg:", farg
    for key in kwargs:
        print "another keyword arg: %s = %s" % (key, kwargs[key])
variable_number_of_kwargs(farg=1, myarg2="two", myarg3=3)

# Here's a super simple example I wrote
def soom(*args):
    return sum(args)
sum(1,2,3)      # Gives an error
soom(1,2,3)     # This works!
