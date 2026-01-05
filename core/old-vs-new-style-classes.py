#!/usr/bin/python2

# Note: In python 3, all classes are new style, so we can ignore this:

class Old: pass
class New(object): pass

old = Old()
new = New()

# This always gives us the "real" type information
print(old.__class__)
print(new.__class__)
# Here's how to get it in a prettier way
print(old.__class__.__name__)
print(new.__class__.__name__)

### THE MAIN DIFFERENCE ###

# When we call type() on an instance...

# New-style classes tell us their type properly
print("type(new) == %s" % type(new))
# Old-style classes just say "I'm an instance"
print("type(old) == %s" % type(old))

# We can see this more clearly using __name__ to clean-up some output cruft
print("type(old) == %s" % type(old).__name__)
print("type(new) == %s" % type(new).__name__)
