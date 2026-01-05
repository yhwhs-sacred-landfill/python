#!/usr/bin/python3

import os, sys

# Functions are first class (of course)
# Class instances are first class (of course)
# Less well known: Classes themselves are first class!
# Even *modules* are first class. (WTFAWESOME!)

class Animal(object):

    kind = "living"

    def __init__(self, name = "Joe", species = "Pig"):
        self.name    = name
        self.species = species

class Nothing(object):
    pass


def get_kind(cls):
    if hasattr(cls, 'kind'): print("Kind: %s" % cls.kind)
    else: print("Kind: of gay")

def call_dot_system(module):
    if hasattr(module, 'system'): module.system("cowsay How 1st-classy!")
    else: print("Object %s isn't system-y" % (module.__name__))

def funky(x): return x**2
funky.kind = 'function'
os.kind = 'The os module'

# We can call get_kind on classes, functions, and even a module!
get_kind(Animal)
get_kind(Nothing)
get_kind(funky)
get_kind(os)

Animal.system = os.system
funky.system = print

call_dot_system(os)
call_dot_system(sys)
call_dot_system(funky)
call_dot_system(Animal)

