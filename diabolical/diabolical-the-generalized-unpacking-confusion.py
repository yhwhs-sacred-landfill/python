#!/usr/bin/python3

"""
    From David Beazley's talk,

    Python Concurrency from the Ground Up

    https://www.youtube.com/watch?v=MCs5OvhV9S4

    Around 42:30, both Dave and the entire crowd are
    confused about why a particular generalized unpacking
    assignment involving an empty list on the left hand side
    worked. Here's the set of situations that makes it work.
"""

def f1(x,y,z):
    return (x,y,z)

def f2(x,y,z):
    return (x,y,[z])

def f3(x,y,z):
    return (x,y,[])

try:
    a,b,[] = f1(1,2,3)
except:
    print(f"Success: f1 syntax failed, as expected.")
else:
    assert False

try:
    a,b,[] = f2(1,2,3)
except:
    print(f"Success: f2 syntax failed, as expected.")
else:
    assert False

try:
    a,b,[] = f3(1,2,3)
except:
    assert False
else:
    print(f"Success: f3 syntax succeeded, as expected.")

# Or, in summary:
def g():
    return (1,2,[])

a, b, [] = g() # This works

# And it seems to be a result of the fact that this works:
[] = []
[] = ()
[] = {}
() = []
() = ()
() = {}

# But these don't work, i.e., we can never have dicts as lvalues.
code1 = '{} = []'
code2 = '{} = ()'
code3 = '{} = {}'
for code in (code1, code2, code3):
    try:
        exec(code)
    except SyntaxError:
        print(f"Got syntax error for '{code}', as expected.")

# This is pretty clearly a sensible degenerate case of the
# syntax that had to be added in order to support generalized
# unpacking.

# That is, it's a degenerate case of the syntax that was
# added to support generalized unpacking assignments like this:
def F():
    return (1,2,3,4,[5,6,7,8,9])
a,*b,c,[d,*e,f] = F()
print([a,b,c,d,e,f])
print("Awesome.")
