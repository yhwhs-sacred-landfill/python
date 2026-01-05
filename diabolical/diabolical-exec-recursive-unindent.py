#!/usr/bin/python3

import os

# First, a minimal example of what we'll be doing.

def minimal_example():
    d = {}
    exec('x = 3', d)
    d.pop('__builtins__')
    assert d == {'x': 3}

minimal_example()

# Now for some fun

init_str = """
    def __init__(self, value):
        self.value = value
        self.name  = __import__("os").environ['USER'].capitalize()

    def say(self):
        print("Name is {0} and value is {1}".format(self.name, self.value))
"""

def unindent(string):
    return '\n'.join([line[1:] for line in string.split('\n')])

def try_create_class(string):
    try:
        classy_dict = {}
        exec(string, classy_dict)
        classy = type('classy', (), classy_dict)
    except IndentationError:
        new_string = unindent(string)
        classy = try_create_class(new_string)

    return classy

classy = try_create_class(init_str)
instance = classy(42)
instance.say()
