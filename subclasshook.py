#!/usr/bin/python3

from abc import ABCMeta

class Mammal(metaclass = ABCMeta):
    @classmethod
    def __subclasshook__(cls, subcls):
        print("In %s.__subclasshook__(%s)"%(cls.__name__, subcls.__name__))
        return True

class Human(Mammal):
    @classmethod
    def __subclasshook__(cls, subcls):
        print("In %s.__subclasshook__(%s)"%(cls.__name__, subcls.__name__))
        return True

print("issubclass(Mammal, Human) == %s" % issubclass(Mammal, Human))
print("issubclass(Human, Mammal) == %s" % issubclass(Human, Mammal))
