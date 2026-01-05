#!/usr/bin/python3

import sys, time, gc

def incref(thing):
    print("In incref, thing.i: %s" % thing.i)
    newref = thing
    return newref

def locref(thing):
    print("In locref, thing.i: %s" % thing.i)
    newref = thing

def gloref(thing):
    print("In gloref, thing.i: %s" % thing.i)
    global newref
    newref = thing

class Object:

    def __init__(self, i):
        self.i = i

    def __del__(self):
        print("In %s.__del__(object %s)" % (type(self).__name__, self.i))
        del self
        time.sleep(0.1)


objs = [Object(i) for i in range(20)]

del objs[18]

ref6 = objs[6]
ref7 = incref(objs[7])
locref(objs[8])
gloref(objs[9])

del objs

print("Sleeping")
time.sleep(1)

print("Wakeup #1")
del ref6
time.sleep(1)

print("Wakeup #2")
del globals()['newref']
time.sleep(1)

print("Wakeup #3")
print("Exiting")

