#!/usr/bin/python3

# types: Seems to be a bunch of constructors that take bytecode!
import types
f = lambda x: x**2
t = types.LambdaType(f.__code__, globals())

# code: Functions for dealing with python bytecode
import code
code.compile_command('x = 2').co_code

# ast: abstract syntax tree
import ast
# The `ast` module helps Python applications to process trees of the 
# Python abstract syntax grammar.  The abstract syntax itself might 
# change with each Python release; this module helps to find out 
# programmatically what the current grammar looks like and allows 
# modifications of it.

