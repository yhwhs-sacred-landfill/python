#!/usr/bin/python3

x = 123

class G:
    def __init__(self): self.__dict__ = globals()

g = G()
print("g.x == %s" % g.x)
# print("g.__file__ == %s\n" % g.__file__)  # Off-topic, but neat


# When we begin, x is 123
print("x == %s" % x)

# Setting g.x writes that value through to x (they're the same object)
g.x = 666
print("x == %s" % x)

# We can even change the global in a function without declaring it global
# This works even if the function was imported from another file,
# effectively allowing us to implement C-like cross-file global namespaces
# in Python. Still, try not to do this. It's usually worth the work to
# banish globals, and you can live without them. Hell, I love Haskell, 
# and there's a sense in which Haskell even forbids *local* variables.

# I don't have to do the import in the crazy-ass way, but I'm an
# irrational fucktard, and I like hyphens better than underscores...
global_changer = __import__("globals-nicer-helper").global_changer
global_changer(g, 'x', 888)
print("x == %s" % x)
