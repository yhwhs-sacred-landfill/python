#!/usr/bin/python3

# More unrelated fun
import sys
import ast

code = """
class Boop(list):
    name = "yo mama"
    age  = 69
    msg  = secret

boop = Boop()
"""

# parse the above class definition using the Abstract Syntax Tree module
parsed = ast.parse(code)
classdef = parsed.body[0]
assignmt = parsed.body[1]   # we don't play with this below

class_name  = classdef.name
class_bases = tuple(getattr(__builtins__, base.id) 
                    for base in classdef.bases)
class_statements = []
for statement in classdef.body:
    if isinstance(statement, ast.Assign):
        target = statement.targets[0]
        value  = statement.value
        if   isinstance(value, ast.Str):
            rhs = repr(value.s)
        elif isinstance(value, ast.Num):
            rhs = value.n
        elif isinstance(value, ast.Name):
            rhs = value.id
        else:
            print(value)
            print(type(value))
            print(dir(value))
            sys.exit("[*] Couldn't parse the above line")
        class_statements.append("%s = %s" % (target.id, rhs))

# build a string of the class's statements
class_body = "\n".join(class_statements)

# essentially metaclass __prepare__ without metaclasses ;D
class_namespace = dict(secret = 'HAHA GOTCHA BITCH!')

# exec the codeblock in the class namespace
exec(class_body, class_namespace)

# call type to build the class object
cls = type(class_name, class_bases, class_namespace)

# check out what we did! :D
print("cls.__name__:    %s" % cls.__name__)
print("cls.__bases__:   %s" % cls.__bases__)
print("cls.name:        %s" % cls.name)
print("cls.age:         %s" % cls.age)
print("cls.msg:         %s" % cls.msg)

