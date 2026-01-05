# dicts.py

__all__ = (
    'Dict',
    'dict_invert',
)

import builtins
from typing import Iterable
from functools import partialmethod
from collections import defaultdict

class Dict(dict):

    def __new__(cls, *args, **kwargs):
        if len(args) == 1 and not kwargs:
            if isinstance(args[0], Dict):
                return args[0]
        return super().__new__(cls, *args, **kwargs)

    def invert(self, multi=False):
        cls = self.__class__
        return cls(dict_invert(self, multi=multi))

    def filter(self, method, func):

        if method not in (methods := ('keys', 'values', 'items')):
            raise ValueError(f"method must be one of {methods}, but got:", method)

        if not callable(func):
            raise TypeError(f"func must be callable, but got:", func)

        select = {
            'keys':   lambda item: item[0],
            'values': lambda item: item[1],
            'items':  lambda item: item,
        }[method]

        items = []
        for item in self.items():
            obj = select(item)
            if func(obj):
                items.append(item)
        return self.__class__(items)

    def filter_by_type(self, method, *types):
        func = lambda obj: isinstance(obj, types)
        return self.filter(method, func)

    filter_keys_by_type = partialmethod(filter_by_type, 'keys')
    filter_values_by_type = partialmethod(filter_by_type, 'values')

    def keys(self, *args):
        return self.filter_keys_by_type(*args) if args else super().keys()

    def values(self, *args):
        return self.filter_values_by_type(*args) if args else super().values()

    def set(self, **kwargs):
        self.update(**kwargs)
        return self

# make these into tests
d = Dict({'a': 1, 'b': 2.3, 'c': 'd', 4: 5, 6.7: 8, 9: 'e', 10.1: 'lol'})
assert d.filter_keys_by_type(str)   == {'a': 1, 'b': 2.3, 'c': 'd'}
assert d.filter_values_by_type(int) == {'a': 1, 4: 5, 6.7: 8}
assert d.filter_keys_by_type(str).filter_values_by_type(int) == {'a': 1}
assert d.keys(str) == d.filter_keys_by_type(str)
assert d.keys(int, str) == d.filter_keys_by_type(int, str)
assert d.values(str) == d.filter_values_by_type(str)
assert d.keys() == dict.keys(d)
assert d.items() == dict.items(d)
assert set(d.values()) == set(dict.values(d))

def dict_invert(d, multi=False):
    """
        Given {k:v for k,v in d.items()},
        returns {v:k for k,v in d.items()}.

        Params
        ======
        multi: build a one-to-many map if multiple keys share the same value.
    """
    new = defaultdict(list)
    for k, v in d.items():
        new[v].append(k)
        if len(new[v]) > 1 and not multi:
            raise ValueError(
                f"Dictionary cannot be reversed. Contains multiple keys "
                f"with the same value. Pass `multi = True` to receive a "
                f"defaultdict as your return value."
            )

    if multi:
        return {k:v for k,v in new.items()}
    else:
        return {k:v[0] for k,v in new.items()}
