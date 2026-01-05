#!/usr/bin/env python3

__all__ = [
    'function',
    'free_variables',
]

import re
import inspect
from inspect import Signature, Parameter
from functools import partial, wraps

def free_variables(sig):
    if callable(sig):
        sig = inspect.signature(sig)
    return {k:v for k,v in sig.parameters.items()
            if v.default is inspect._empty}

class function0:
    def __new__(cls, func):
        self = object.__new__(cls)
        self.func = func
        self.sig = normalize_signature(inspect.signature(func))
        self.__signature__ = self.sig

        self.__name__ = getattr_recursive(
            func, '__name__', follow='func'
        )
        self.__qualname__ = getattr_recursive(
            func, '__qualname__', follow='func')
        return self

    def __call__(self, *args, **kwds):
        bound = self.sig.bind_partial(*args, **kwds)
        bound.apply_defaults()
        f = partial(self.func, **bound.arguments)
        if len(free_variables(f)) == 0:
            return f()
        else:
            return function0(f)

    def __repr__(self):
        return f"{self.__name__}{self.sig}"


def getattr_recursive(obj, attr, follow):
    try:
        return getattr(obj, attr)
    except AttributeError:
        return getattr_recursive(getattr(obj, follow), attr, follow)


def normalize_signature(sig):
    if callable(sig):
        sig = inspect.signature(sig)
    params = sig.parameters
    free = {}
    bound = {}
    for name, param in params.items():
        if (param.kind == Parameter.KEYWORD_ONLY
        and param.default is not inspect._empty):
            bound[name] = param
        elif (param.kind == Parameter.KEYWORD_ONLY
        and param.default is inspect._empty):
            free[name] = Parameter(
                name,
                Parameter.POSITIONAL_OR_KEYWORD,
                default = param.default,
            )
        else:
            free[name] = param
    new = inspect.Signature(list(free.values()) + list(bound.values()))
    return new

