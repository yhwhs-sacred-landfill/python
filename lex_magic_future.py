#!/usr/bin/python3

import re
import copy
from concurrent.futures import Future

_tokens = {}

class MetaDict(dict):

    def __init__(self):
        print('MetaDict __init__', self)

    def __getitem__(self, key):
        print('MetaDict __getitem__', self, key)
        try:
            import builtins
            return getattr(builtins, key)
        except (AttributeError, NameError):
            pass
        if key not in _tokens:
            _tokens[key] = Future()
            return _tokens[key]
        else:
            if isinstance(_tokens[key], Future):
                future = _tokens[key]
                if future.done():
                    return future.result()
                else:
                    return future
            else:
                return super().__getitem__(key)

    def __setitem__(self, key, value):
        print('MetaDict __setitem__', self, value)
        if key in _tokens:
            prev = _tokens[key]
            if isinstance(prev, Future):
                prev.set_result(value)
                _tokens[key] = value
            else:
                super().__setitem__(key, value)
        else:
            super().__setitem__(key, value)

class Meta(type):

    @classmethod
    def __prepare__(meta, name, bases):
        print(f"MetaDict __prepare__({meta}, {name}, {bases})")
        d = MetaDict()
        return d

    def __new__(meta, clsname, bases, attributes):

        # Create attributes for use in the actual class body
        cls_attributes = {
            #str(key): str(val) if isinstance(val, Future) else val
            key: val
            for key, val in attributes.items()
        }
        cls = super().__new__(meta, clsname, bases, cls_attributes)
        return cls

class Class(metaclass=Meta):
    print("Class class body")


class MyClass(Class):

    print("MyClass class body")

    tokens = { NAME, AGE, SEX }

    NAME = 42

    print(tokens)

    __import__('IPython').embed()


