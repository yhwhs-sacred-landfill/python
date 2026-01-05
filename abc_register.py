#!/usr/bin/python3

# If we want a class that is a subclass of tuple, that's easy.
class SubTuple(tuple):
    pass

assert issubclass(SubTuple, tuple)
assert isinstance(SubTuple(), tuple)

# But if we want a class that tuple is a subclass of,
# we can do that with abstract base classes!

from abc import ABC

class SuperTuple(ABC):
    pass

SuperTuple.register(tuple)

assert issubclass(tuple, SuperTuple)
assert isinstance(tuple(), SuperTuple)

