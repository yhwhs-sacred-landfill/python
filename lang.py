#!/usr/bin/env python3


def lmap(f, l):
    return list(map(f, l))


def lfilter(f, l):
    return list(filter(f, l))


def lzip(*args):
    return list(zip(*args))


def compose(*args):
    from functools import reduce
    compose_two = lambda f, g: (lambda x: f(g(x)))
    return reduce(compose_two, args)


def getprop(obj, attr):
    """
    Like getattr(), but treats object attributes and dictionary keys the same.
    This prevents us from having to remember whether we're supposed to type
    object.thing or object['thing'], which is typically an implementation 
    detail and should properly be abstracted out in N% of use cases.
    This does that.
    """
    try:    return obj.__getattribute__(attr)
    except: pass
    try:    return obj.__getitem__(attr)
    except: pass
    raise AttributeError(f"Can't get attribute {attr} from object {obj}.")
