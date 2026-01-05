#!/usr/bin/python3

class MetaMetaClass(type):
    __repr__ = lambda s: "Yo bitch, I'm a god"


# Metaclasses need to be a subclass of type
class MetaClass(type, metaclass=MetaMetaClass):

    __repr__ = lambda s: "Yo bitch, I'm a class"

    def __new__(cls, name, bases, dct):
        print("In %s.__new__" % cls.__name__)
        return type.__new__(cls, name, bases, dct)

    def __init__(self, name, bases, dct):
        print("In %s.__init__" % self.__class__.__name__)

        # Setting attributes on the classes we'll return
        self.name = 'cake'

        # Setting properties on the classes we'll return
        def getx(self):
            print("In getter of class %s" % self.__class__.__name__)
            return __import__("random").randint(0,10)
        self.x = property(getx)
        del getx

        # Setting magic methods on the classes we'll return
        self.__repr__ = lambda s: "Yo bitch, I'm a instance"


class Class(metaclass=MetaClass):

    # Can't use __name__, because __name__ == "__main__"
    print("[*] Executing definition of %s" % __qualname__)

    def __new__(cls):
        print("In %s.__new__" % cls.__name__)
        obj = object.__new__(cls) # object, super(), or any superclass
        if (obj.x % 2 == 0):
            obj.name = "Overridden, biatch!"
        return obj

    def __init__(self):
        print("In %s.__init__" % self.__class__.__name__)
        self.game = 'cock'


print("[*] Instantiating instance of %s" % Class.__name__)
c = Class()

print()
print("c.name == %s" % c.name)
print("c.game == %s" % c.game)
print(c)
print(Class)
print(MetaClass)
print("c.x == %s" % c.x)
