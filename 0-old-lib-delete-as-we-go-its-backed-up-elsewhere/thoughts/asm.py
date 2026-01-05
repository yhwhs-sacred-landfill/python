#!/usr/bin/env python3

__all__ = [
    'Opcode',
    'Bytecode',
]

import re
import dis
import sys
import opcode
import functools

from types import CodeType
from typing import Union, Optional

from __future__ import annotations

from slang import is_instance


def get_co_tuple(code:CodeType, opcode:Opcode) -> tuple:
    if isinstance(opcode, int) and not isinstance(opcode, Opcode):
        opcode = Opcode(opcode)
    name = opcode.name
    verb = opcode.verb
    noun = opcode.noun
    if verb not in ('LOAD', 'STORE'):
        return None
    if name in {'STORE_DEREF', 'LOAD_DEREF', 'LOAD_CLOSURE'}:
        raise NotImplementedError(f"TODO: {name}")
    if noun == 'CONST':
        return code.co_consts
    if noun == 'FAST':
        return code.co_varnames
    if noun == 'GLOBAL':
        return code.co_names
    if noun == 'NAME':
        return code.co_names
    raise NotImplementedError(verb, noun)


def resolve_name(code:CodeType, opcode:Opcode, oparg:Oparg):
    tup = get_co_tuple(code, opcode)
    if tup is None:
        return oparg
    else:
        return tup[oparg]


class Opcode(int):

    @classmethod
    def from_name(cls, s):
        return cls(dis.opmap[s])

    @functools.cached_property
    def name(self):
        return dis.opname[self]

    @functools.cached_property
    def verb(self):
        i = self.name.find('_')
        return self.name[:i]

    @functools.cached_property
    def noun(self):
        i = self.name.find('_')
        return self.name[i+1:]

    def is_load(self):
        return self.verb == 'LOAD'

    def is_store(self):
        return self.verb == 'STORE'

    @property
    def load(self):
        return loader

    def get_co_tuple(self, code):
        return get_co_tuple(code, self)


class Oparg(int):
    pass


class Op(tuple):

    """
        A tuple of (opcode, oparg) with extra semantics.
    """

    def __new__(cls, *args):
        if len(args) == 2 and is_instance(args, tuple[int, int]):
            a, b = args
        elif len(args) == 1 and len(arg := args[0]) == 2:
            a, b = arg
        else:
            raise ValueError(f"Cannot instantiate opcode from: {args}")
        pair = (Opcode(a), Oparg(b))
        self = tuple.__new__(cls, pair)
        return self

    def __init__(self, *args):
        pass

    @property
    def code(self):
        return self[0]

    @property
    def arg(self):
        return self[1]

    def __repr__(self):
        cls_name = self.__class__.__name__
        return f"({self.code.name}, {self.arg})"

    def get_co_tuple(self, code) -> tuple:
        opcode, oparg = self
        return get_co_tuple(code, opcode)

    def resolve_name(self, code) -> str:
        return resolve_name(code, *self)


class Bytecode(list):

    def __init__(self, arg=None):
        if callable(arg):
            self._func = arg
            self._code = arg.__code__
            self._bytes = arg.__code__.co_code
        elif isinstance(arg, CodeType):
            self._func = None
            self._code = arg
            self._bytes = arg.co_code
        else:
            raise TypeError(type(arg), arg)
        it = iter(self._bytes)
        ops = [Op(code, arg) for code, arg in zip(it, it)]
        super().__init__(ops)


    def __repr__(self):
        code = self._code
        lst = [(op.code.name, self.resolve_name(op)) for op in self]
        return repr(lst)

    def get_co_tuple(self, arg):
        code = self._code
        return arg.get_co_tuple(code)

    def resolve_name(self, op):
        return resolve_name(self._code, *op)


def foo():
    x = 2
    print(f"x is {x}")
    print(f"y is {y}")


bytecode = Bytecode(foo)

