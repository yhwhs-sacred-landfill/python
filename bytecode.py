#!/usr/bin/env python3

import dis

def print_bytecode(mode):
    code = compile("""'Hudson'""", __name__, mode)
    bytecode = dis.disassemble(code)
    print(bytecode)

    code = compile("""'Hud' + 'son'""", __name__, mode)
    bytecode = dis.disassemble(code)
    print(bytecode)



# Meaning of the compilation mode:
# 'exec' for compiling a module
# 'single' for compiling a single interactive statement
# 'eval' to compile an expression.

print('='*42)

print_bytecode(mode='eval')

print('='*42)

# 'single' is used by the python interactive shell.
# notice it compiles a print statement into the bytecode.
print_bytecode(mode='single')

print('='*42)

print_bytecode(mode='exec')

print('='*42)

