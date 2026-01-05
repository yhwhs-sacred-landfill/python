#!/usr/bin/env python3

__all__ = [
    'import_lazy',
]

import types
import importlib

class import_lazy(types.ModuleType):

    def __init__(self, name):
        super().__init__(name)

    def __getattr__(self, attr):
        module = importlib.import_module(self.__name__)
        return getattr(module, attr)

    def __dir__(self):
        module = importlib.import_module(self.__name__)
        return dir(module)


