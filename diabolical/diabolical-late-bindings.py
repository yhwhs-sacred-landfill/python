#!/usr/bin/python3

# Implementing late binding, analogous to Haskell's "where" statement


# One way
def where(code, **bindings):
    (lambda **kws: exec(code, kws))(**bindings)

where("print(x**2)", x = 4)


# This works too
def where(code, **bindings):
    (lambda kws: exec(code, kws))(bindings)

where("print(x**2)", x = 5)


# Time for some serious waffling
open('/tmp/boop.py', 'w').write("""
from jlib import visible
print("name: %s" % name)
for k,v in visible(locals()).items():
    print("%s -> %s" % (k,v))
""")

contents = open('/tmp/boop.py', 'r').read()
where(contents, name = "Yo mama", age = 69)

