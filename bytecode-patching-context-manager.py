#!/usr/bin/env python3

import dis
import sys
import inspect
import IPython

var3 = 0

def foo():
    var1 = 42
    var2 = 69
    print(var3)


def good():
    var1 = 42
    var2 = 69
    var3 = 666
    print(var3)


def opcodes(code):
    bytecode = code.co_code
    for n in range(0, len(bytecode), 2):
        opcode = bytecode[n]
        oparg = bytecode[n+1]
        opname = dis.opname[opcode]
        if opcode in dis.hasconst:
            argval = code.co_consts[oparg]
        elif opcode in dis.hasfree:
            argval = code.co_freevars[oparg]
        elif opcode in dis.haslocal:
            argval = code.co_varnames[oparg]
        elif opcode in dis.hasname:
            argval = code.co_names[oparg]
        else:
            argval = oparg
        yield (n, opcode, oparg, opname, argval)


class bind:

    def __init__(self, func, **kwds):
        self.func = func
        self.kwds = kwds
        self.old_code = self.func.__code__

    def __enter__(self):
        func = self.func
        kwds = self.kwds

        if not kwds:
            return

        code = func.__code__
        new_bytecode = []
        for n, opcode, oparg, opname, argval in opcodes(code):
            for key, val in kwds.items():
                if opname == 'LOAD_GLOBAL' and argval == key:
                    co_consts   = code.co_consts
                    co_names    = code.co_names
                    co_varnames = code.co_varnames
                    co_nlocals  = code.co_nlocals

                    pre_ops = []
                    pre_ops += [dis.opmap['LOAD_CONST'], len(co_consts)]
                    pre_ops += [dis.opmap['STORE_FAST'], len(co_names)]

                    post_ops = []
                    post_ops += [dis.opmap['LOAD_FAST'], len(co_names)]

                    new_bytecode = pre_ops + new_bytecode + post_ops

                    code = code.replace(co_varnames=(*co_varnames, key))
                    code = code.replace(co_names=tuple(n for n in co_names if n != key))
                    code = code.replace(co_consts=(*co_consts, val))
                    code = code.replace(co_nlocals=co_nlocals - 1)
                else:
                    new_bytecode += [opcode, oparg]

        bytecode = bytes(new_bytecode)
        code = code.replace(co_code=bytecode)
        self.new_code = code
        func.__code__ = self.new_code
        return self

    def __exit__(self, exc_type, exc, tb):
        self.func.__code__ = self.old_code
        if exc is not None:
            raise

#dis.dis(good.__code__)
#print('='*42)
#dis.dis(foo.__code__)

with bind(foo, var3=666):
    # dis.dis(foo.__code__)
    foo()
