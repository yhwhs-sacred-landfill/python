#!/usr/bin/python3

# vars([object])
# Return the __dict__ attribute for a module, class, instance, or any
# other object with a __dict__ attribute.

# Objects such as modules and instances have an updateable __dict__ 
# attribute; however, other objects may have write restrictions on their 
# __dict__ attributes (for example, classes use a dictproxy to prevent 
# direct dictionary updates).

# Without an argument, vars() acts like locals(). Note, the locals 
# dictionary is only useful for reads since updates to the locals 
# dictionary are ignored.


class Thing(object):
    s = "Yo mama"
    def __init__(self, x): 
        self.x = x
    def funky(self):
        print("%s is so fat" % self.s)


t = Thing(69)
print("vars(t) == %s" % vars(t))
print("vars(Thing) == %s" % vars(Thing))


import os
if 'system' in vars(os): getattr(os, 'system')('cowsay boop')
