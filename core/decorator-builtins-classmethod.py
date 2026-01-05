#!/usr/bin/python3

# There are three main decorators that really form "part of the language"
# @classmethod
# @staticmethod
# @property

####################
### @classmethod ###
####################

# @classmethod: useful for making alternative class constructors
# It can be called either on the Class, such as C.f(), or on an instance,
# such as C().f(). The instance is ignored except for its class.
# When a normal method is invoked, the interpreter inserts the instance
# object as the first positional parameter, self. When a class method is
# invoked, the class itself is given as the first parameter, often called
# cls. This is useful for creating alternative class constructors because
# it implicitly receives the class itself as its first argument, allowing
# us to write things like the example below. 
# This is sexier than passing a bunch of flags/kwargs to __init__().
class C:
    def __init__(self, data):
        self.data = data

    @classmethod
    def fromfile(cls, path):
        data = [line.strip() for line in list(open(path, 'r'))]
        return cls(data)

c = C("cake")
print(c.data)

c = C.fromfile("TODAY")
print(c.data)

