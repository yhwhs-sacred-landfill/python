#!/usr/bin/env python3

import textwrap

#####################################

# arbitrarily long lambdas with exec

sum_to_n = lambda n: (
    local := locals().copy(),
    code := textwrap.dedent("""\
        s = 0
        for k in range(n):
            s += k
        retval = s
        """),
    exec(code, {}, local),
    local['retval'],
    )[-1]

assert sum_to_n(101) == 5050

#####################################

# write a function to let us write arbitrarily
# long inline functions, thus allowing us to
# use the python 'def' statement as if it were
# an expression

def makefunc(code, locs=None):
    locs = locs or {}
    code = textwrap.dedent(code)
    exec(code, locs, locs)
    callables = [v for k,v in locs.items() if callable(v)]
    return callables[-1]

squared = makefunc("""
def foo(x):
    return x**2
"""
)
assert squared(10) == 100


#####################################

# using the above to call functions that accept a function
# as oneliners without the restrictions of lambdas and without 
# having previously defined the function in question.

def caller(f, *args):
    return f(*args)

# inline function expression
assert 27 == caller(
    func := makefunc("""\
        def xtothex(x):
            return x**x
    """),
    3
)

# if the namespace has multiple callables, return the last one
assert 28 == caller(
    makefunc("""\
        def xtothex(x):
            return x**x
        def foo(x):
            return xtothex(x) + 1
    """),
    3
)

# make sure we're not polluting the global namespace
try:
    xtothex
except NameError:
    pass
else:
    raise Exception("xtothex is defined when it shouldn't be!")

# however, we have access to xtothex via the name func
assert func(3) == 27


#####################################

# functions with dynamic scope:
# the variable names you have access
# to depend on who calls you!
import sys

def makefunky(code):
    locs = {}
    frame = sys._getframe(0)
    while frame.f_back is not None:
        locs |= frame.f_locals
        frame = frame.f_back
    code = textwrap.dedent(code)
    exec(code, locs, locs)
    exec(code, names := {}, names)
    locs_callables = {k:v for k,v in locs.items() if callable(v)}
    name_callables = {k:v for k,v in names.items() if callable(v)}
    return locs_callables[list(name_callables)[0]]

def funcmaker():
    return makefunky("""\
    def squared(x):
        try:
            return x**2 + secret
        except:
            return x**2
    """)

f = funcmaker()
assert f(4) == 16

def funcmaker_too():
    secret = 42
    return funcmaker()


f = funcmaker_too()
assert f(4) == 16+42
