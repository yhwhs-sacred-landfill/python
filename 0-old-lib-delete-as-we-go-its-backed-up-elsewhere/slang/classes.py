#!/usr/bin/env python3

__all__ = [
    'ensure_class',
    'new_subclass',
    'is_instance',
]

def ensure_class(obj : object) -> type:
    if isinstance(obj, type):
        return obj
    else:
        return type(obj)

def new_subclass(obj, clsname=None, bases=(), clsdict=None):
    cls = ensure_class(obj)
    clsname = f"{cls.__name__}Subclass" if clsname is None else clsname
    clsdict = {} if clsdict is None else clsdict
    return type(clsname, bases, clsdict)


def is_instance(obj, cls):

    """
        Turducken typing.
    """
    import types
    import typing

    if isinstance(cls, tuple):
        for scls in cls:
            if is_instance(obj, scls):
                return True
        else:
            return False

    if type(cls) is typing._UnionGenericAlias:
        if cls.__origin__ is typing.Union:
            # We end up in this block both for typing.Union and typing.Optional.
            # It works for both types because the Optional generic is defined such that
            # typing.Optional[cls].__args__ = (cls, NoneType)
            return is_instance(obj, cls.__args__)

    if not isinstance(cls, types.GenericAlias):
        return isinstance(obj, cls)

    if not is_instance(obj, cls.__origin__):
        return False

    ocls = cls.__origin__
    args = cls.__args__

    if ocls is list:
        assert len(args) == 1
        itemcls = args[0]
        for item in obj:
            if not is_instance(item, itemcls):
                return False
        return True
    if ocls is dict:
        assert len(args) == 2
        keycls, valcls = args
        for key, val in obj.items():
            if not is_instance(key, keycls):
                return False
            if not is_instance(val, valcls):
                return False
        return True
    if ocls is tuple:
        for sobj, scls in zip(obj, args):
            if not is_instance(sobj, scls):
                return False
        return True

    raise TypeError(obj, cls)

