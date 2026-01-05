#!/usr/bin/python3

class Thing(object): pass
thing = Thing()

print("Checking whether Thing is callable")
print("callable(Thing) == %s\n"   % callable(Thing))
print("Checking whether thing is callable")
print("callable(thing) == %s\n" % callable(thing))

print("Trying to call Thing instance anyway")
try: 
    thing()
except Exception as e:
    print("%s: I told you it wasn't callable...\n" % type(e).__name__)

print("Adding __call__ method to Thing class\n")
Thing.__call__ = lambda self: print("Yo mama so fat!")

print("Checking whether thing is callable")
print("callable(thing) ==", callable(thing))
print("Trying to call Thing instance again")
try: thing()
except TypeError: print("You shouldn't see this message in the output")
