#!/usr/bin/env python3

__all__ = [
    'localmodule',
    'find_spec',
    'find_module',
]

import types
import importlib

def localmodule(names, name='module', stacklevel=1):
    from slang import localdict
    module = types.ModuleType(name)
    dct = localdict(names, stacklevel=stacklevel+1)
    module.__dict__.update(dct)
    return module

def find_spec(name):
    return importlib.util.find_spec(name)

def find_module(name):
    return importlib.util.find_spec(name).origin

