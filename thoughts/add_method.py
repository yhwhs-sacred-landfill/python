#!/usr/bin/env python3

from functools import  wraps

def set(self:dict, **kwds):
    self.update(kwds)
    return self

def invert(self:dict):
    return {v:k for k,v in self.items()}

def promote(obj):
    cls = obj.__class__
    name = cls.__name__
    newcls = type(name, (cls,), {})
    return newcls(obj)

def add_methods(obj, *funcs):
    obj = promote(obj)
    for func in funcs:
        bound_method = func.__get__(obj)
        setattr(obj, func.__name__, bound_method)
    return obj

d = {}
d = add_methods(d, set)
d.set(x=42, y=69).set(z=88)

