#!/usr/bin/python3

# There are three main decorators that really form "part of the language"
# @classmethod
# @staticmethod
# @property

#####################
### @staticmethod ###
#####################

# @staticmethod is applied to methods to make them "static", i.e. 
# basically a normal function, but accessible through the class 
# namespace. This can be useful when the function is only needed inside 
# this class (its name would then be prefixed with _), or when we want 
# the user to think of the method as connected to the class, despite an 
# implementation which doesn’t require this.
# A static method does not receive an implicit first argument. 
# To declare a static method, do this:
#
# NOTE: Without using the staticmethod decorator, we can still call
# C.f(), but we can't call C().f(). As far as I can tell, all the
# staticmethod decorator does is allow us to call Class-level functions
# on instances, and not just on the class itself. Why does this matter?
# Another note: There may be some namespace issues I've missed (e.g., 
# what information inside the class a staticmethod vs classmethod vs
# "undecorated" method has access to.

class C:
    @staticmethod
    def f(x):
        print(x)

C.f(3)
