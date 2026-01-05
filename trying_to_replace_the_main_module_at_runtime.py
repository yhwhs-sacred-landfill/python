#!/usr/bin/env python3

import sys
from types import ModuleType

class moduledict(dict):
    def __getitem__(self, item):
        print(f"Trying to get item {item!r}")
        return super().__getitem__(item)


class Module(ModuleType):
    def __init__(self, name):
        self.__name__ = name
        self.__file__ = "Idk dude"
        builtins.globals = lambda: moduledict(old_builtins.__dict__.copy() | {'x':69})
        self.__builtins__ = builtins


old_builtins = __import__('builtins')
sys.modules['__main__'] = Module('__main__')

# When we run 'python' with no arguments and then run 'import hooker':
# * __file__ is "Idk dude"
# * globals() returns {'x': 69}

