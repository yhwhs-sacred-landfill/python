#!/usr/bin/python3

import sys

# We can use the built-in __import__ function, which takes module name
# as a string, and returns a module object. That's pretty basic, so to
# start, let's assign __import__ to another name, and use it that way
gimmie = __import__
gimmie('os').system('cowsay beep')


# Note: Typing "import os as a" does the following:
# (1) Stores the pair 'a' : '<module 'os'> in globals()
# (2) Stores the pair 'os': '<module 'os'> in sys.modules
# Here, we do the first of these manually
globals()['a'] = __import__("os")
a.system('cowsay boop')


# Here, we manually do both of the things mentioned above
sys.modules['b'] = __import__('os')     # import os as b    (1st half)
globals()['b']   = sys.modules['b']     # b = __import__("os")
b.system('cowsay borp')


# Normally, when we import a module, the module object is not only put
# in sys.modules but also stored in the current namespace so that we can
# access its functions as modname.funcname()
c = __import__('os')
c.system('cowsay barp')


# We can do the same thing as above, but from within a function.
# In the function, we modify the global namespace to add the module.
sys.modules['d'] = __import__('os')
def func(): globals()['d']   = sys.modules['d']
func()
d.system('cowsay bwip')


# Storing "None" in sys.modules[modulename] means "modulename not found"
sys.modules['numpy'] = None
try:
    import numpy as e
except ImportError:
    import os as e
finally:
    e.system('cowsay bwap')

# Using importlib (the most pointless example of all)
# Let's do it weirdly...
# Somehow, this works even with an empty sys.path, even though
# general imports (e.g., importing bs4) don't work when sys.path is empty
import importlib
sys.path = []
f = importlib.import_module('os')
f.system('cowsay blap')


# One final spurt of goofballery
ifp = open('/usr/lib/python3.4/os.py', 'r')
ofp = open('/tmp/gay.py', 'w')
ofp.write(ifp.read())
[fp.close() for fp in (ifp, ofp)]
sys.path = ['/tmp']
__import__("gay").system('cowsay blam')


# Okay, one more, but this is just getting ridiculous ;)
exec(open('/usr/lib/python3.4/os.py', 'r').read())
system('cowsay kablam!')


