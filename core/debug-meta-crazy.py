#!/usr/bin/python3

import os, sys, re, glob
from functools import wraps

# A metaclass that builds singletons, or rather,
# classes that are their own instances.
# This isn't at all necessary. It's just fun.
# However, it lets us manipulate property attributes on the class
# object itself, instead of on an instance (e.g., Config.spaces += 1).
class SingletonMetaclass(type):
    def __new__(meta, name, bases, dct):
        # replacing type with super() works too
        cls = type.__new__(meta, name, bases, dct)
        # create an *instance*
        obj = cls()
        # return it if someone tries to instantiate us
        cls.__call__    = lambda s: obj
        # return the instance *as the class*!
        return obj


class Config(metaclass = SingletonMetaclass):
    """Configuration for the debugging tools in this module"""
    _spaces = 0
    _indent = False
    def get_spaces(self): return self._spaces if (self._indent) else 1
    def set_spaces(self, value): self._spaces = value
    spaces = property(get_spaces, set_spaces)

print("Testing if Config is a singleton: %s" % ( Config() == Config() ))
print("Testing if Config fathers itself: %s" % ( Config() == Config   ))
print()

def log_function_calls(func):
    """Function decorator that logs a function's entry and exit."""
    @wraps(func)
    def wrapped(*args, **kwargs):
        Config.spaces += 1
        print("[*]%sEntering: %s" % (Config.spaces*' ', func.__name__))
        func(*args, **kwargs)
        print("[*]%sExiting:  %s" % (Config.spaces*' ', func.__name__))
        Config.spaces -= 1
    return wrapped


def log_method_calls(cls):
    """Class decorator that logs entry and exit of every method call"""
    olddict = cls.__dict__
    newdict = {}
    for key in olddict:
        newdict[key] = olddict[key]
        if callable(olddict[key]):
            newdict[key] = log_function_calls(newdict[key])
    return type("%s_fucked" % cls.__qualname__, (), newdict)


@log_method_calls
class Class:

    def __init__(self, arg = 69):
        self.arg = arg
        self.method()

    def method(self):
        self.arg += 1
        self.waffle()

    def waffle(self):
        if os.getcwd() != '/':
            print("Yo bitch")


# Code examples start here
if __name__ == "__main__":

    @log_function_calls
    def funky():
        print("Cake")
    funky()

    # Create an instance of our super-logged class
    c = Class()
