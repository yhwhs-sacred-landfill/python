#!/usr/bin/python3

import os
import sys
import weakref

class probability:

    def __init__(self):

        self.default = 0
        self.values = weakref.WeakKeyDictionary()

    def __get__(self, instance, owner):

        return self.values.get(instance, self.default)

    def __set__(self, instance, value):
        if not (0 <= value <= 1):
            raise ValueError("Probabilities must be between 0 and 1.")
        self.values[instance] = value

    def __delete__(self, instance):
        del self.values[instance]

class Event:

    """ Descriptors are most useful when each instance
        has an attribute with the same name as the class
        level variable that defines the descriptor.
    """

    prob = probability()

    def __init__(self, name, prob):
        self.name = name
        self.prob = prob


__import__('IPython').embed()

a = Event('good instance a', 0.5)
b = Event('good instance b', 1.0)
c = Event('good instance c', 0.0)
d = Event('fucked instance', -0.1)
e = Event('fucked instance', 1.1)

