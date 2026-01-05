#!/usr/bin/env python

# "Closing over a function" is like currying in Haskell
def mult_closure(x):
    def wrapped(y):
        return x * y
    return wrapped
mult_by_three = mult_closure(3)
mult_by_three(5)


# This allows us to make wrappers for bad functions
def bad_function(num):
    return num / 0

def make_it_good(bad_func):
    def safe_func(num):
        try: 
            bad_func(num)
        except:
            print("The bad function unleashed zombies!")
    return safe_func

good_function = make_it_good(bad_function)
good_function(10)
