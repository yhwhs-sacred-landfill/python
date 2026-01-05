#!/usr/bin/python3

import os
import sys
import ast
from jlib import *

tree = ast.parse("""
number = 69
def funky(myarg, mykwd = "mydefault"):
    squared = myarg**2
    print(myarg, mykwd)
    return squared
funky(number, mykwd = "hahaha")
""")

statements = tree.body
for statement in statements:
    attrs = visible(dir(statement))
    print("statement %s: %s" % (type(statement).__name__, attrs))
    for key in attrs:
        val = getattr(statement, key)
        print("\t%s: %s" % (key, val))
        subattrs = visible(dir(val))
        for subkey in subattrs:
            subval = getattr(val, subkey)
            print("\t\t%s: %s" % (subkey, subval))


# The general structure
funcdef = statements[1]
funcdef.args.args[0].arg    # 'myarg'
funcdef.args.args[1].arg    # 'mykwd'
funcdef.name                # 'funky'
funcdef.returns             # None      (the *definition* returns None)
body = funcdef.body
assign  = body[0]
expr    = body[1]
retstmt = body[2]

# This is how the statement "squared = myarg**2" is parsed
assign.targets[0].id        # 'squared'
assign.value.left.id        # 'myarg'
assign.value.op             # <_ast.Pow at 0x7f5c0bfc4cc0>
assign.value.right.n        # 2

expr.value.func.id          # print
expr.value.args             # [<_ast.Name at blah>, <_ast.Name at blah>]
expr.value.args[0].id       # 'myarg'
expr.value.args[1].id       # 'mykwd'


ast.dump(assign)
ast.dump(expr)
ast.dump(retstmt)

statement = statements[1]

for obj in ast.walk(statement):
    print(obj)
    for attr in visible(dir(obj)):
        print("\t%s" % attr)

for obj in ast.iter_child_nodes(statement):
    print(obj)
    for attr in visible(dir(obj)):
        print("\t%s" % attr)

##########################
### YES FUCKING YES!!! ###
##########################

def injecty():
    print("[*] Yo mama so fat")

def victim(msg):
    print(msg)

# Get the source code of each function, and build an AST object!
victimtree = ast.parse(inspect.getsource(victim))
injecttree = ast.parse(inspect.getsource(injecty))

exprsV = victimtree.body[0].body
exprsI = injecttree.body[0].body

victimtree.body[0].body = exprsI + exprsV

code = compile(victimtree, 'None', 'exec')
exec(code)
victim('Hello there')


### EVEN BETTER ###
def injecty():
    print("[*] Yo mama so fat")
    print("[*] How fat is she?")

def victim(msg):
    print(msg)

# Get the source code of each function, and build an AST object!
victimtree = ast.parse(inspect.getsource(victim))
injecttree = ast.parse(inspect.getsource(injecty))

exprsV      = victimtree.body[0].body
exprsI      = injecttree.body[0].body
exprsPre    = [exprsI[0]]
exprsPost   = [exprsI[1]]

victimtree.body[0].body = exprsPre + exprsV + exprsPost

code = compile(victimtree, 'None', 'exec')
exec(code)
victim('Hello there')


### CHANGING ARGUMENT VALUES IN THE MIDDLE OF EXECUTION!!! :D ###
def injecty():
    print("!!!YO MAMA SO FAT!!!")
    arg = 69

def victim(arg = 42):
    print("Nothing can ever...")
    print("...come between us")
    print("arg = %s" % arg)

# Get the source code of each function, and build an AST object!
victimtree = ast.parse(inspect.getsource(victim))
injecttree = ast.parse(inspect.getsource(injecty))

exprsV      = victimtree.body[0].body
exprsI      = injecttree.body[0].body

victimtree.body[0].body = [exprsV[0]] + exprsI + exprsV[1:]

code = compile(victimtree, 'None', 'exec')
exec(code)
victim()

