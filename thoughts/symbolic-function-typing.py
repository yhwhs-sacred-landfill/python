#!/usr/bin/env python3

import inspect
from inspect import Parameter, Signature

class Symbol:

    blacklist = '_ipython_canary_method_should_not_exist_'

    def __init__(self, requirements=None, parent=None):
        self.requirements = requirements or {}
        self.parent = parent

    def require(self, name, *args):
        requirement = (name, *args)
        try:
            child = dict.__getitem__(self.requirements, requirement)
        except KeyError:
            child = self.child()
            dict.__setitem__(self.requirements, requirement, child)
        return child

    def child(self):
        child = self.__class__(parent=self)
        return child

    def __getattr__(self, attr):
        if attr in self.blacklist:
            raise AttributeError
        return self.require('__getattr__', attr)

    def __getitem__(self, item):
        return self.require('__getitem__', item)

    def __call__(self, *args, **kwds):
        args_params = [Parameter(f"arg{n}", Parameter.POSITIONAL_OR_KEYWORD)
                        for n,v in enumerate(args)]
        kwds_params = [Parameter(f"{k}", Parameter.POSITIONAL_OR_KEYWORD)
                        for k,v in kwds.items()]
        params = args_params + kwds_params
        signature = inspect.Signature(params)
        bound = signature.bind(*args, **kwds)
        formatted_arguments = [f"{k}={v}" if k in kwds else f"{v}" 
                                for k,v in bound.arguments.items()]
        return self.require('__call__', *formatted_arguments)

    def __add__(self, other):
        return self.require('__add__', other)

    def __radd__(self, other):
        return self.require('__radd__', other)

    def root(self):
        while self.parent is not None:
            self = self.parent
        return self

    def _recurse(self, prefix=()):
        for requirement, child in self.requirements.items():
            result = (*prefix, *requirement)
            yield result
            yield from child._recurse(prefix=result)

    def flatten(self):
        return list(self.root()._recurse())

    def print(self, indent=2):
        width = indent
        def print_recursively(self, indent=0):
            for requirement, child in self.requirements.items():
                space = ' '*indent
                print(f"{space}{requirement}")
                print_recursively(child, indent=indent+width)
        print_recursively(self.root())

    def print_flat(self):
        for requirement in self.flatten():
            print(requirement)


def foo(x):
    y = x['stuff'].load('daily')
    z = x['other'].do('something')
    return y + 42


def bar(x):

    return 

bar(Symbol(), Symbol())

s = Symbol()
ty = foo(s)
ty.print()
ty.print_flat()

