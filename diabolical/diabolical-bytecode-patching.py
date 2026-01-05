#!/usr/bin/python3

import dis
import types

separator = lambda n=42: print("="*n)

def oldfunc(x, y=1):
    pow_n = 3
    result = (x + y) ** pow_n
    return abs(result)


def print_code_object(function):
    for attr in dir(function.__code__):
        if attr.startswith('co_'):
            print("\t%s = %s" % (attr, function.__code__.__getattribute__(attr)))


def patch_function(old_function, new_bytecode, inplace = False):

    old_code = old_function.__code__
    new_code = types.CodeType(
                        old_code.co_argcount,
                        old_code.co_kwonlyargcount,
                        old_code.co_nlocals,
                        old_code.co_stacksize,
                        old_code.co_flags,
                        new_bytecode,
                        old_code.co_consts,
                        old_code.co_names,
                        old_code.co_varnames,
                        old_code.co_filename,
                        old_code.co_name,
                        old_code.co_firstlineno,
                        old_code.co_lnotab,
                        old_code.co_freevars,
                        old_code.co_cellvars,
    )

    if inplace:
        old_function.__code__ = new_code
        return old_function
    else:
        new_function = types.FunctionType(new_code, globals())
        return new_function


print_code_object(oldfunc)

ADD_OPCODE = dis.opmap['BINARY_ADD'].to_bytes(1, byteorder='little')
SUB_OPCODE = dis.opmap['BINARY_SUBTRACT'].to_bytes(1, byteorder='little')

separator()

x, y = 3, 1

output = oldfunc(x, y)  # The result is: 64
print(f"0. oldfunc({x}, {y}) returned {oldfunc(x, y)}")

# replace BINARY_ADD (0x17) at position #12 with BINARY_SUBTRACT (0x18) in the function's bytecode.
payload = oldfunc.__code__.co_code
binary_add_index = oldfunc.__code__.co_code.find(ADD_OPCODE)
payload = payload[0:binary_add_index] + SUB_OPCODE + payload[binary_add_index+1:]

# now rewrite the function to use the new bytecode.

separator()

# 1. first do it without modifying the original function in place.
newfunc = patch_function(oldfunc, payload, inplace = False)

print(f"1. newfunc({x}, {y}) returned {newfunc(x, y)}")
print(f"1. oldfunc({x}, {y}) returned {oldfunc(x, y)}")

separator()

# 2. now do it where we *do* modify the original function in place.
newfunc = patch_function(oldfunc, payload, inplace = True)

print(f"2. newfunc({x}, {y}) returned {newfunc(x, y)}")
print(f"2. oldfunc({x}, {y}) returned {oldfunc(x, y)}")

separator()

# change it back
binary_sub_index = newfunc.__code__.co_code.find(SUB_OPCODE)
payload = payload[0:binary_sub_index] + ADD_OPCODE + payload[binary_sub_index+1:]
oldfunc = patch_function(oldfunc, payload, inplace = False)
print(f"3. newfunc({x}, {y}) returned {newfunc(x, y)}")
print(f"3. oldfunc({x}, {y}) returned {oldfunc(x, y)}")

separator()

