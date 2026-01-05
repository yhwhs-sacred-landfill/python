#!/usr/bin/python3

class MyMeta(type):

    # This is the __repr__ that will be called when we try to print
    # instances of MyMeta (i.e., the classes it creates)
    __repr__ = lambda s: "Yo bitch, I'm a class"

    def __new__(cls, name, bases, dct):
        print("In %s.__new__" % cls.__name__)
        # Note: The final line could be:
        # return super(MyMeta, cls).__new__(cls, name, bases, dct)
        # if we wanted to take into account the possibility that the
        # metaclass might have its own metaclass.
        return type.__new__(cls, name, bases, dct)

    def __init__(self, name, bases, dct):
        print("In %s.__init__" % self.__class__.__name__)

        # This is presumably to make sure the __init__ on any
        # meta-meta-classes will be called, should they exist.
        # Everything works without it.
        # super(MyMeta, self).__init__(name, bases, dct)

        # Setting attributes on the classes we'll return
        self.name = 'cake'

        # Setting properties on the classes we'll return
        def getx(self):
            print("In getter owned by an instance of class %s" 
                % self.__class__.__name__)
            return __import__("random").randint(0,10)
        self.x = property(getx)
        del getx

        # Setting magic methods on the classes we'll return
        self.__repr__ = lambda s: "Yo bitch, I'm an instance"

    # Can't seem to assign attributes to MyClass instances
    # unless we return cls from __call__
    # However, having a __call__ method here in the metaclass seems to
    # fuck-up our ability to override magic methods in instances of the 
    # metaclass (i.e., in the classes we create). For example, consider
    # the reassignment of __repr__ above. As it stands, it doesn't work.
    # However, if we comment-out the function __call__ below this,
    # it *does* work. There's clearly something I'm missing, and it may 
    # have to do with descriptors, since I'm calling a function-like
    # object that isn't a function, and getting unexpected behavior.
    # 
    # def __call__(self):
    #     print("In MyMeta.__call__")
    #     self.__init__(self)
    #     return self


class MyClass(metaclass=MyMeta):

    print("[*] Executing definition of %s" % __qualname__)

    def __new__(cls):
        print("In %s.__new__" % cls.__name__)
        return object.__new__(cls)  # Can change object to any superclass

    def __init__(self):
        print("In %s.__init__" % self.__class__.__name__)
        self.game = 'cock'


# When we do this, MyClass.__init__ is called, *unless*
# MyMeta.__call__ exists, in which case it is called first.
# Inside MyMeta.__call__, we are free to call the Metaclass 
# instance's __init__ (i.e., the class's __init__), but then we have
# to manually return that class or else things get weird.
print("[*] Instantiating instance of MyClass")
c = MyClass()
print("c.name == %s" % c.name)
print("c.game == %s" % c.game)
print(c)
print(MyClass)
print("c.x == %s" % c.x)
