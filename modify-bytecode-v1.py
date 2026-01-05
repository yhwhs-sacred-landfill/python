#!/usr/bin/env python3

import dis
import sys
import inspect
import IPython


def foo():
    var1 = 42
    var2 = 69
    print(var1)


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


def modify_bytecode(func):
    code = func.__code__
    new_bytecode = []
    for n, opcode, oparg, opname, argval in opcodes(code):
        if opname == 'LOAD_FAST' and argval == 'var1':
            idxs = [i for i, name in enumerate(code.co_varnames) if name == 'var2']
            assert len(idxs) == 1
            new_oparg = idxs[0]
            new_bytecode += [opcode, new_oparg]
        else:
            new_bytecode += [opcode, oparg]
    bytecode = bytes(new_bytecode)
    func.__code__ = func.__code__.replace(co_code=bytecode)


modify_bytecode(foo)
foo()

