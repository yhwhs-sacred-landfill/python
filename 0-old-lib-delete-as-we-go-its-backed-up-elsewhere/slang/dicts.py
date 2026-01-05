#!/usr/bin/env python3

__all__ = [
    'localdict',
    'dict_diff',
    'dict_add',
    'dict_sub',
    'dict_bool',
    'dict_flatten',
]

def localdict(names, stacklevel=1) -> dict:
    """
        return a dictionary mapping names to the
        values of those names in the current namespace.

        name = 'Lancelot'
        age = 42
        job = 'Knight'

        localdict('name age job')
        localdict(['name', 'age', 'job'])
    """

    import sys
    import typing

    if isinstance(names, str):
        names = names.split(' ')
    elif isinstance(names, typing.Iterable):
        names = list(names)
    else:
        raise TypeError(f"Unrecognized type:", type(names), names)
    frame = sys._getframe(stacklevel)
    result = {}
    for name in names:
        value = eval(name, frame.f_globals, frame.f_locals)
        result[name] = value
    return result


def dict_diff(a:dict, b:dict) -> dict:
    """ difflib style diff by dict key. """
    return {k: (A, B) for k in a|b if (A := a.get(k, ...)) != (B := b.get(k, ...)) }

def dict_add(a:dict, b:dict, /, *, type=int) -> dict:
    return {k: a.get(k, type()) + b.get(k, type()) for k in a|b}

def dict_sub(a:dict, b:dict, /, *, type=int) -> dict:
    return {k: a.get(k, type()) - b.get(k, type()) for k in a|b}

def dict_bool(a:dict, /, *, type=int) -> dict:
    return {k:v for k,v in a.items() if v != type()}

def dict_flatten(dct:dict):
    new = {}
    for k,v in dct.items():
        if not isinstance(v, dict):
            new[k] = v
        else:
            for k2,v2 in flatten(v).items():
                new[f"{k}.{k2}"] = v2
    return new


