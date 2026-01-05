#!/usr/bin/python3

# http://stackoverflow.com/questions/674304/pythons-use-of-new-and-init
# http://eli.thegreenplace.net/2011/08/14/python-metaclasses-by-example/

# A metaclass is just the class of a class. 
# And a class' __call__ method controls what happens when you call 
# instances of the class.

# So a metaclass' __call__ method controls what happens when you call a 
# class; i.e. it allows you to redefine the instance-creation mechanism 
# from start to finish. 

# This is the level at which you can most elegantly implement a 
# completely  non-standard instance creation process such as the 
# singleton pattern.


# In Python, everything is an object. And that includes classes. 
# In fact, classes in Python are first-class objects: they can be 
# created at runtime, passed as parameters and returned from functions, 
# and assigned to variables.


# From help(type)
# class type(object)
#  |  type(object_or_name, bases, dict)
#  |  type(object) -> the object's type
#  |  type(name, bases, dict) -> a new type


#################################
### MAKING CLASSES AT RUNTIME ###
#################################

def make_class(**kwattrs):
    return type('MyClass', (object,), dict(**kwattrs))

myclass = make_class(foo=2, bar=4)
x = myclass()
x.foo, x.bar


# The class "myclass" was:
# (a) created at runtime, 
# (b) returned from a function, and
# (c) assigned to a variable.

# Doing it all at once
type('Thingy', (object,), dict(foo=2, bar=4))().foo


class C:
    pass

c = C()
c.__class__     # Class of c:    C
C.__class__     # Class of C:    type
type.__class__  # Class of type: type

c.__class__
c.__class__.__class__
c.__class__.__class__.__class__


# So type is the class of Python classes!

# In other words:
# c is a C object,
# C is a type object,
# type is a type object

# Since classes are objects in Python, it makes sense that they also 
# have a class, and it's nice to know there's a built-in class (type) 
# serving the role of being the class of classes.

# A metaclass is defined as "the class of a class". Any class whose 
# instances are themselves classes, is a metaclass. So, according to 
# what we've seen above, this makes type a metaclass - in fact, the most 
# commonly used metaclass in Python, since it's the default metaclass of 
# all classes.


# Let's build a class from scratch
dct = {}
dct['m'] = lambda self, arg: print("arg is %s" % arg)
dct['x'] = 69
MyClass = type("Object", (object,), dct)
# MyClass = type("Object", (), dct)  # Works too
del dct

# Now we can use the class
obj = MyClass()
obj.m(obj.x)
obj.__class__   # Prints __main__.Object
obj.__class__ == MyClass

# Having seen that example, now note the following neat thing:

# Since a metaclass is the class of a class, it is used to construct 
# classes (just as a class is used to construct objects). But wait a 
# second, don't we create classes with a standard class definition? 
# Definitely, but what Python does under the hood is the following:

# When it sees a class definition, Python executes it to collect the 
# attributes (including methods) into a dictionary.

# When the class definition is over, Python determines the metaclass of 
# the class. Let's call it Meta

# Eventually, Python executes Meta(name, bases, dct), where:
# Meta is the metaclass, so this invocation is instantiating it.
# * name is the name of the newly created class
# * bases is a tuple of the class's base classes
# * dct maps attribute names to objects, listing all of the class's attrs


# So what happens when we define...

class MyClass(object):
    foo = 2

# ...is this: MyClass has no __metaclass__ attribute, so type is used 
# instead, and the class creation is done as:

MyClass = type(name, bases, dct)

# If, on the other hand, MyClass does have a metaclass defined:

class MyClass(object):
    __metaclass__ = MyMeta
    foo = 2

# Then the class creation is done as:

MyClass = MyMeta(name, bases, dct)

# So MyMeta should be implemented appropriately to support such calling 
# form and return the new class. It's actually similar to writing a 
# normal class with a pre-defined constructor signature.


# So when the call to MyMeta is done above, 
# what happens under the hood is this:

MyClass = MyMeta.__new__(MyMeta, name, bases, dct)
MyMeta.__init__(MyClass, name, bases, dct)


### NOTE! Important syntax difference between python 2 and 3 ###

# Python 2
class ExampleClass(object):
    __metaclass__ = type
    pass

# Python 3
class ExampleClass(metaclass=type):
    pass

### A CONCRETE EXAMPLE ###

class MyMeta(type):

    def __new__(meta, name, bases, dct):
        print('-----------------------------------')
        print("Allocating memory for class named %s" % name)
        print("meta  = %s" % str(meta))
        print("bases = %s" % str(bases))
        print("dct   = %s" % str(dct))
        return super(MyMeta, meta).__new__(meta, name, bases, dct)

    def __init__(cls, name, bases, dct):
        print('-----------------------------------')
        print("Initializing class %s" % name)
        print("cls   = %s" % str(cls))
        print("bases = %s" % str(bases))
        print("dct   = %s" % str(dct))
        super(MyMeta, cls).__init__(name, bases, dct)


# When python executes the following code (code for the MyClass class)
# it will set:
#   name  = "MyClass"
#   bases = ()
#   dct   = {'foo':<function_object>, 
#            'barattr':2,
#            '__qualname__':'MyClass'
#            '__module__':'__main__'
#           }
#
# ...and finally, it will execute
#
# MyMeta(name, bases, dct)
# 
# in the same way that it usually calls 
# 
# type(name, bases, dct)
#
# To clarify:
# MyClass = MyMeta(name, bases, dct)
# When the call to MyMeta is done above, this happens under the hood:
# 
# MyClass = MyMeta.__new__(MyMeta, name, bases, dct)
# MyMeta.__init__(MyClass, name, bases, dct)


class MyClass(metaclass=MyMeta):
    barattr = 2
    def foo(self, x = 0): print("Parameter is %s" % x)

obj = MyClass()



