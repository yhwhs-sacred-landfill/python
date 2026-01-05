#!/usr/bin/env python2

# Suppose we define a function that eats a function and returns a modfied version.
def logger(function):
    def wrapped(*args, **kwargs):
        print("Arguments were: %s, %s" % (args, kwargs))
        return function(*args, **kwargs)    # Call the real function
    return wrapped

# Here are two (and a half) ways to apply the modification

# Way 1: Using decorators
@logger
def my_auto_wrapped_func(x, y):
    return x * y

# Way 2: Manually closing over the function 
# (i.e., manually applying the metafunction)
def my_func(x, y):
    return x * y
my_manually_wrapped_func = logger(my_func)

# Way 2.5: Manually closing over lambdas!
my_manually_wrapped_func_with_lambdas = logger(lambda x, y: x * y)

# Notice that we then get the same results in all three cases below:
my_auto_wrapped_func(3, 4)
my_auto_wrapped_func(x = 3, y = 4)

my_manually_wrapped_func(3, 4)
my_manually_wrapped_func(x = 3, y = 4)

my_manually_wrapped_func_with_lambdas(3, 4)
my_manually_wrapped_func_with_lambdas(x = 3, y = 4)


#######################
### ANOTHER EXAMPLE ###
#######################

def doItTenTimes(func):
    def wrapper(*args, **kwargs):
        for i in range(10):
            func(*args, **kwargs)
    return wrapper

# Applying the modifier with decorators
@doItTenTimes
def say(line):
    print line

# Applying the modifier manually
def say(line):
    print line
sing = doItTenTimes(say)
sing('cake')

# This only works in python3, or python2 with __future__
sing = doItTenTimes(print)
sing('cake')


#######################
### HASKELL-Y STUFF ###
#######################

def applyFuncTwice(f):
    def wrapper(x):
        return f(f(x))
    return wrapper

# Modifying the function using decorators
@applyFuncTwice
def timesTwo(n):
    return 2*n

# Modifying the function manually (closures)
def timesTwo(n):
    return 2*n
timesFour = applyFuncTwice(timesTwo)


### BEING A GODDAMN WEIRDO ###

def dec(f):
    print("Decorating")
    return f

@dec
def f(): print("Inside function")


def Dec(f): return lambda: print("Decorating %s" % f())

@Dec
def f(): return "Inside function"


DEC = lambda f: (lambda: print("Decorating %s" % f()))

@DEC
def f(): return "Inside function"
