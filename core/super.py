#!/usr/bin/python3

# super([type[, object-or-type]])

# Return a proxy object that delegates method calls to a parent or 
# sibling class of type. This is useful for accessing inherited methods 
# that have been overridden in a class. The search order is same as that 
# used by getattr() except that the type itself is skipped.

# If the 2nd argument is omitted, the super object returned is unbound.
# If the 2nd argument is an object, isinstance(obj, type) must be true.
# If the 2nd argument is a type, issubclass(type2, type) must be true
# (this is useful for classmethods).

# There are two typical use cases for super. In a class hierarchy with 
# single inheritance, super can be used to refer to parent classes 
# without naming them explicitly, thus making the code more 
# maintainable. This use closely parallels the use of super in other 
# programming languages.

# The 2nd use case is to support cooperative multiple inheritance in a 
# dynamic execution environment. This use case is unique to Python...


#############################
### SINGLE INHERITANCE V1 ###
#############################

class A:
    def method(self):
        print("Version A of method called")

class B(A):
    def method(self):
        print("Version B of method called")

class C(B):
    def method(self):
        print("Version C of method called")

a = A()
b = B()
c = C()

c.method()              # Version C of method called
super(C, c).method()    # Version B of method called
super(B, c).method()    # Version A of method called


#############################
### SINGLE INHERITANCE V2 ###
#############################

class A:
    x = 'a'
    def method(self):
        print("Version A of method called")

    def parentmethod(self):
        try:    super().method()
        except: print("Parent class has no such method")

class B(A):
    x = 'b'
    def method(self):
        print("Version B of method called")

    def parentmethod(self):
        try:    super().method()
        except: print("Parent class has no such method")

class C(B):
    x = 'c'
    def method(self):
        print("Version C of method called")

    def parentmethod(self):
        try:    super().method()
        except: print("Parent class has no such method")

    def grandmethod(self):
        try:    super().parentmethod()
        except: print("Parent class has no such parentmethod")


c = C()

super(C, c).x == 'b'
super(B, c).x == 'a'

super(c.__class__, c).x == 'b'

issubclass(C, B) == True
issubclass(C, A) == True


c.method()                      # Version C of method called

c.parentmethod()                # Version B of method called
super(C, c).method()            # Version B of method called

c.grandmethod()                 # Version A of method called
super(C, c).parentmethod()      # Version A of method called
super(B, c).method()            # Version A of method called

############################
### MULTIPLE INHERITANCE ###
############################

class A:
    x = 'a'
    def method(self):
        print("Version A of method called")

class B1(A):
    x = 'b1'
    def method(self):
        print("Version B1 of method called")

class B2(A):
    x = 'b2'
    def method(self):
        print("Version B2 of method called")

class C(B1, B2):
    x = 'c'
    def method(self):
        print("Version C of method called")
        # Note: super().method() is the same as
        # super(C, self).method()

a  = A()
b1 = B1()
b2 = B2()
c  = C()

super(C,  c).x  == 'b1'
super(B1, c).x  == 'b2'
super(B2, c).x  == 'a'

super(C,  C).x  == 'b1'
super(B1, C).x  == 'b2'
super(B2, C).x  == 'a'

super(B1, b1).x == 'a'
super(B2, b2).x == 'a'
super(B2,  c).x == 'a'

# It's generally easier to do this:
A.x  == 'a'
B1.x == 'b1'
B2.x == 'b2'
C.x  == 'c'


c.method()

s = super(C, c)
s.method()

c.method()
super(C, c).method()
super(B, c).method()

isinstance(c, C) == True
isinstance(s, C) == False
isinstance(s, B) == False







