#!/usr/bin/python2

from __future__ import print_function
from __future__ import division
import sys

### Manually add to top-level namespace ###
globals()['words'] = 'two pairs of pants'
print(words)

### Manual import ###
lib = type('', (), dict(a='yo', b='bitches'))   # make a thing
sys.modules['library'] = lib                    # add it to sys.modules
globals()['library']   = sys.modules['library'] # add it to namespace
print(library.a, library.b)                     # now it's a variable!

### Get all the names for an object ##
sentence = "Yo mama so fat she be like damn that bitch fat!"
suntunce = sentence
sundance = suntunce

def getname(obj):
    namespace = globals()
    names = [name for name in namespace if namespace[name] is obj]
    return names

names = getname(sentence)
for name in names:
    print("%s: %s" % (name, globals()[name]))

# import traceback
# stack = traceback.extract_stack()

def log(f):
    def wrapped(*args, **kwargs):
        print("[*] Entering %s" % f.__name__)
        f(*args, **kwargs)
    return wrapped


def cake():
    for i in range(4):
        print(i)

def caller():
    cake()

from copy import copy
globaldict = copy(globals())
for f in globaldict:
    if callable(globaldict[f]):
        print("callable: %s" % f)

print("[*] BEGIN")
caller()



def play(arg1, arg2, kwarg1 = True, kwarg2 = 69):
    local_var1 = "Hey there"
    local_var2 = lambda s: callable(s)
    pass

code = play.__code__
if 0:
    print(dir(code))
    print(code.co_filename)
    print(code.co_varnames)
    print(code.co_nlocals)
    print(code.co_names)
    print(code.co_name)
    print(code.co_consts)

# True for variables that don't start with an underscore
isvisible = lambda s: (s[0] != '_')

# Get all the names for an object
def getnames(obj, verbose = False, show = False):
    namespace = globals()
    cond  = lambda s: isvisible(s) if (not verbose) else True
    names = [n for n in namespace if namespace[n] is obj and cond(n)]
    if show: [print(x) for x in names]
    return names

# Introspect an object
def introspect(obj, verbose = False, show = False):
    cond = lambda s: isvisible(s) if (not verbose) else True
    ret  = sorted([attr for attr in dir(obj) if cond(attr)])
    if show:
        try:    label = getnames(obj)[0] + ": "
        except: label = ""
        [print("%s%s" % (label, x)) for x in ret]
    return ret


print("[*] Testing jlib functions")
introspect(code, show = True)
alias = introspect
kx = introspect
ka = introspect
kb = introspect
kc = introspect
names = getnames(introspect)
print(names)

