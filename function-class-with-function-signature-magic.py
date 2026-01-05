#!/usr/bin/env python3

import sys
import inspect
from inspect import Parameter, Signature

from slang import is_instance


class function:

    FLAGS = dict(
        typed=True,
    )

    def __init__(self, func):
        self.func = func
        self.flags = self.FLAGS

    @property
    def name(self):
        return self.func.__name__

    @name.setter
    def name(self, value):
        self.func.__name__ = value

    def signature(self):
        return inspect.signature(self.func)

    def parameters(self):
        return self.signature().parameters

    def kinds(self):
        params = self.parameters()
        return {k: p.kind for k, p in params.items()}

    def set(self, **kwds):
        for k, v in kwds.items():
            self.flags[k] = v
        return self

    def get(self, key, default=None):
        return self.flags.get(key, default)

    def _typed_call_enter(self, *args, **kwds):
        sig = self.signature()
        ba = sig.bind(*args, **kwds)
        ba.apply_defaults()
        dct = dict(ba.arguments)
        for k,p in sig.parameters.items():
            p = sig.parameters[k]
            assert p.name == k
            v = ba.arguments[k] # bound value
            ty = p.annotation
            if (ty is not p.empty):
                if not isinstance(ty, type):
                    raise ValueError(f"annotation is not a type: {ty}")
                if not is_instance(v, ty):
                    try:
                        v_cast = ty(v)
                    except Exception as e:
                        v_cast = ...
                    if not is_instance(v_cast, ty):
                        raise TypeError(
                            f"function {self.name} received value {k}={v!r} "
                            f"which is not compatible with required type {ty.__name__}"
                        )
                    else:
                        ty0 = v.__class__.__name__
                        ty1 = ty.__name__
                        print(f"function {self.name} received value {k}={v!r} of type {ty0} "
                              f"consistent with type {ty1}, cast value to {v_cast!r}."
                        )
                        v = v_cast
            else:
                print(f"function {self.name}'s parameter {k} has no annotation.")
            dct[k] = v
        return dct

    def _typed_call_exit(self, result):
        sig = self.signature()
        ty = sig.return_annotation
        if ty is not sig.empty:
            if not is_instance(result, ty):
                try:
                    result_cast = ty(result)
                except:
                    result_cast = ...
                ty0 = result.__class__.__name__
                ty1 = result_cast.__class__.__name__
                if not is_instance(result_cast, ty):
                    raise TypeError(f"return type mismatch: got {result} of type {ty0}")
                else:
                    ty0 = ty.__name__
                    print(f"function {self.name} returned value {result!r} consistent "
                          f"with type {ty0}, cast value to {result_cast!r}"
                    )
                    result = result_cast
        else:
            print(f"function {self.name} has no return annotation.")
        return result

    def __call__(self, *args, **kwds):
        if self.get('typed'):
            ba = self._typed_call_enter(*args, **kwds)
            args=()
            kwds = ba

        result = self.func(*args, **kwds)

        if self.get('typed'):
            self._typed_call_exit(result)

        return result

    def __repr__(self):
        return inspect.getsource(self.func)


@function
def foo(base:float, power:int) -> float:
    return base**power

foo(3, 2)


@function
def too(base:int, power:int) -> float:
    return base**power

too(3, 2)

