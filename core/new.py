#!/usr/bin/python3



# __new__ is the actual *constructor*
# __init__ is really the initializer

# __new__(cls, [...)
# __new__ is the first method to get called in an object's
# instantiation. It takes the class, then any other arguments that it 
# will pass along to __init__. __new__ is used fairly rarely, but it 
# does have its purposes, particularly when subclassing an immutable 
# type like a tuple or a string. I don't want to go in to too much 
# detail on __new__ because it's not too useful, but it is covered in 
# great detail in the Python docs.

class StandardClass(object):
    def __init__(self, x):
        self.x = x

### Normal way to create a StandardClass object
standard = StandardClass(5)
standard.x == 5

### Deconstructing this process

# __new__ step
newguy = object.__new__(StandardClass)
type(newguy) is StandardClass
hasattr(newguy, 'x')    # False, because we haven't called __init__ yet!
 
# __init__ step
StandardClass.__init__(newguy, 5)
hasattr(newguy, 'x')    # True now, because we called __init__
newguy.x == 5

### Controlling __new__ even more!
class NewClass(object):

    def __new__(cls):
        # obj = object.__new__(cls)
        obj = super(NewClass, cls).__new__(cls)
        obj.a = 69
        return obj

    def __init__(self):
        if self.a == 69:
            self.x = 5
 
newed = NewClass()
newed.x == 5
type(newed) == NewClass

# __new__ is incredibly powerful (and dangerous) because you manually 
# return an object. There are no limitations to the type of object you 
# return (e.g., see next example).

# If __new__ doesn't return an instance of the class it's bound to 
# (e.g. GimmeFive), it skips the Constructor Step entirely
# as in the following example...
class GimmeFive(object):
    def __new__(cls, *args, **kwargs):
        return 5
 
    def __init__(self,x):
        self.x = x

five = GimmeFive()
five == 5
isinstance(five, int) is True
hasattr(five, "x")  # False, because __init__ was skipped.


# Using the above fact, we can create a retarded monstrosity

class A:
    def __new__(cls):
        return super(A, cls).__new__(B)
    def __init__(self):
        self.name = "A"
 
class B:
    def __new__(cls):
        return super(B, cls).__new__(A)
    def __init__(self):
        self.name = "B"
 
a = A()
b = B()
type(a) == B
type(b) == A
hasattr(a, "name")      # False, because __init__ is never called
hasattr(b, "name")      # False, because __init__ is never called

a = super(A, A).__new__(B)
type(a) == B

# These seem to behave similarly, as far as I can tell.
# Still not sure why to use the super() call...

class A(object):

    def __new__(cls):
        print("In __new__ for object of type: %s" % cls)
        obj = object.__new__(cls)
        return obj

    def __init__(self):
        print("In __init__")

class B(object):

    def __new__(cls):
        print("In __new__ for object of type: %s" % cls)
        obj = super(B, cls).__new__(cls)
        return obj

    def __init__(self):
        print("In __init__")

class SubA(A): pass
class SubB(B): pass

A()
B()
SubA()
SubB()

# Trying to find a reason to use __new__

# Lists are mutable, so subclassing them kinda works
class List(list):
    def __init__(self, l):
        [self.append(x) for x in l]
        self.name = "List"
        self.game = "Cockfighting"

l = List([1,2,3])

# Tuples are immutable, so subclassing them isn't as easy
# Note: I have no idea what I'm doing here...
class Tuple(tuple):
    def __name__(cls, *args):
        return tuple([arg for arg in args])

    def __init__(self):
        self.name = "Tuple"
        self.game = "Cockfighting"

t1 = Tuple.__new__(tuple, [1,2,3])
t2 = Tuple.__new__(Tuple, [1,2,3])
(t1 == t2) == True
