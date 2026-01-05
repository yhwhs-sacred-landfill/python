#!/usr/bin/python3

### EVERYTHING (KINDA) THAT YOU NEED TO KNOW ABOUT THE NAMESPACE ###
### BEHAVIOR AND CALLING SYNTAX OF FUNCTIONS INSIDE OF CLASSES!! ###

class C:
    # Defining a function as a class attribute
    def attribfoo(x):       print("attribfoo says %s" % x)

    # Defining a function as a standard method
    def methodfoo(self, x): print("methodfoo says %s" % x)

    @staticmethod
    def staticfoo(x):       print("staticfoo says %s" % x)

    @classmethod
    def classyfoo(cls, x):  print("classyfoo says %s" % x)


# Calling on the class
C.attribfoo(3)          # attribfoo says 3
C.methodfoo(3)          # Error
C.staticfoo(3)          # staticfoo says 3
C.classyfoo(3)          # classyfoo says 3

# Calling on instances
C().attribfoo(3)        # Error
C().methodfoo(3)        # methodfoo says 3
C().staticfoo(3)        # staticfoo says 3
C().classyfoo(3)        # classyfoo says 3

# Getting tricky
C.attribfoo(C(), 3)     # Error
C.methodfoo(C(), 3)     # methodfoo says 3
C.staticfoo(C(), 3)     # Error
C.classyfoo(C(), 3)     # Error

# Since this only works for methodfoo, let's look at this.
# Methods can be "bound" or "unbound" (binding is just currying)
# where the function of two arguments C.methodfoo is turned into a
# function of one argument C().methodfoo == C.methodfoo(C(), __)
print(C.methodfoo)      # <function C.methodfoo at blah blah blah>
print(C().methodfoo)    # <bound method C.methodfoo of blah blah blah>

# Moreover, note that only the classmethod is "bound" at the top level
print(C.attribfoo)  # <function __main__.C.attribfoo>
print(C.methodfoo)  # <function __main__.C.methodfoo>
print(C.staticfoo)  # <function __main__.C.staticfoo>
print(C.classyfoo)  # <bound method type.classyfoo of blah blah blah>

# All of these seem to be callable in the same way 
# from inside other classes and functions. :)



### WOAH, NEAT DIFFERENCE BETWEEN PYTHON 2 AND 3 ###
# We all know that a method wants an instance as its first argument.
# However, in Python 2 it must be an instance of that class.
# While in Python 3 it could be anything. Let's try to do that then:

class B:
    def __init__(self, x):
        self.x = x

class C:
    def show(self):
        print(self.x)

C.show(B(3))
# In python 3, this prints 3
# In python 2, it's a TypeError.
