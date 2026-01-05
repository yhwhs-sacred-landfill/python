#!/usr/bin/python3

import os, sys, re, glob

# Inheritance violates encapsulation in a subtle way that mere method
# invocation doesn't. Here's an example of how that's the case.

class Base:

    def a(self):
        print("In Base.a")
        Base.b(self)    # This works the same after overriding b in child
        self.b()        # This changes after overriding b in child

    def b(self):
        print("In Base.b")

class Child(Base):

    # Overriding method b() in this subclass also changes the behavior
    # of method a(), which we didn't override, because method a() in 
    # Base happens to dispatch to b. This means that an accidental 
    # implementation detail of Base.a() affects the behavior of a() in
    # subclasses of Base, *even if those subclasses don't override a!*
    def b(self):
        print("In Child.b")


child = Child()

# Still works as expected
child.b()
print()

# Here's the subtle violation of encapsulation.
# Overriding a method in a subclass can change the behavior of *other*
# publicly accessible methods in the superclass that dispatched to the
# now-overridden method.
child.a()
