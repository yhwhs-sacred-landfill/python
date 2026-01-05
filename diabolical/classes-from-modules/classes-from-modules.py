#!/usr/bin/python3

def build_class_from_module(modulename):
    module = __import__(modulename)
    print("[*] Import: object of type %s" % type(module).__name__)
    cls = type(modulename, (object,), module.__dict__)
    print("[*] Create: object of type %s" % type(cls).__name__)
    return cls

Class = build_class_from_module("Class")
Class.boop()

print("hasattr(Class, 'x') == %s" % hasattr(Class, 'x'))

c = Class()

print("hasattr(c, 'x')     == %s" % hasattr(c, 'x'))
print("hasattr(Class, 'x') == %s" % hasattr(Class, 'x'))
print("c.x == %s" % c.x)

c.boop()

print("type(c).__name__     == %s" % type(c).__name__)
print("type(Class).__name__ == %s" % type(Class).__name__)

# Testing that assigning new attributes to instances 
# does not also assign those attributes to the class.
print("hasattr(c, 'y')     == %s" % hasattr(c, 'y'))
print("hasattr(Class, 'y') == %s" % hasattr(Class, 'y'))
c.y = 666
print("hasattr(c, 'y')     == %s" % hasattr(c, 'y'))
print("hasattr(Class, 'y') == %s" % hasattr(Class, 'y'))
print("c.y == %s" % c.y)

print("type(c.boop).__name__     == %s" % type(c.boop).__name__)
print("type(Class.boop).__name__ == %s" % type(Class.boop).__name__)

c()
