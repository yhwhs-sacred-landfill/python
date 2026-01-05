#!/usr/bin/env python3

def foo():
    s = 0
    for k in range(100):
        s += k

import opcode
code = foo.__code__
s_index = code.co_varnames.index('s')
load = bytes([opcode.opmap['LOAD_FAST'], s_index])
retval = bytes([opcode.opmap['RETURN_VALUE'], 0])
new_code = code.co_code[:-2] + load + retval
code = code.replace(co_code = new_code)
foo.__code__ = code
lol = foo()
print(lol)
