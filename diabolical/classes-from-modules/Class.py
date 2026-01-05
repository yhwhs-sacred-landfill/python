#!/usr/bin/python3

# Doesn't appear to be necessary
__qualname__ = "Class"

@staticmethod
def __new__(cls):
    return object.__new__(cls)

def __init__(self):
    self.x = 69

def __call__(self):
    print("Called __call__ on instance of type %s" % type(self).__name__)
    return self

@classmethod
def boop(self):
    # prints 'Method boop called on obj of type type'
    print("Method boop called on obj of type %s" % type(self).__name__)

def beep(self):
    # prints 'Method beep called on obj of type Class'
    print("Method beep called on obj of type %s" % type(self).__name__)


