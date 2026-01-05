#!/usr/bin/env python3

import pickle

def f(x):
    return x**2

g_string = """
def g(x):
    return x**2
"""

h = lambda x: x**2

exec(g_string, globals())

pickle.dumps(f)
pickle.dumps(g)
pickle.dumps(h)
