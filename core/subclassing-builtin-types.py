#!/usr/bin/python3

# Note: When inheriting from list, I kept looking for which __xxx__
# attribute would let us access the underlying list.
# It turns out to be much simpler than that. It's just "self."

# This is how to access the "list" when inheriting from list.
class List(list):
    def __init__(self):
        self.append(3)
        self.append(5)
        self += [69,666,42]
        self.comment = "A super cool subclass of list"

l = List()
print(l.comment)
print(l)


# This is how to access the "dict" when inheriting from dict.
class Dict(dict):
    def __init__(self):
        self['a'] = 1
        self['b'] = 2
        self['c'] = 3
        self.comment = "A super cool subclass of dict"

d = Dict()
print(d.comment)
print(d)


# This is how to access the tuple when inheriting from tuple.
class Tuple(tuple):
    def __init__(self, me):
        self.comment = "A super cool subclass of tuple"

t = Tuple((1,2,3))
print(t.comment)
print(t)


# This is how to access the tuple when inheriting from tuple.
class Object(object):
    def __init__(self, dictionary):
        self.__dict__ = dictionary
        self.comment = "A super cool subclass of object"

    def __repr__(self):
        return repr(self.__dict__)

o = Object(dict(a=1, b=2, c=3, obj=List(), cls=List))
print(o.comment)
print(o)
