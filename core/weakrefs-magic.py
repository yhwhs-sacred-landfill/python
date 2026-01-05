#!/usr/bin/python3

# Weak reference objects have no methods and no attributes besides
# ref.__callback__. A weak reference object allows the referent to be 
# obtained, if it still exists, by calling it.

import weakref

class Object:
    pass

o = Object(); print("Creating instance: o = Object()")

print("o.__weakref__ == None gives: %s" % (o.__weakref__ == None))

r = weakref.ref(o); print("Setting: r = weakref.ref(o)")

print("o.__weakref__ == r gives: %s" % (o.__weakref__ == r))

print("The non __stuff__ way to see the same thing:")
print("weakref.getweakrefs(o)[0] == r gives: %s" \
    % (weakref.getweakrefs(o)[0] == r))

# Just as a reminder to myself, here's the basic usage of weakrefs
# print("o is r() gives: %s" % (o is r()))

