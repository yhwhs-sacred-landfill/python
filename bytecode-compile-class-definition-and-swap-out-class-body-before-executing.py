#!/usr/bin/env python3

"""
    compile a class definition, then swap out the codeblock
    of the class body with another codeblock before executing
    the code in the module's namespace. 
"""

import dis
import opcode

source = """
class C:
    x = 42
"""

code = compile(source, '', 'single')

co_consts = code.co_consts
old_classbody, *rest = co_consts

def make_class_body(qualname):
    import textwrap
    source = textwrap.dedent(f"""
        __module__ = __name__
        __qualname__ = {qualname!r}
        x = 69
    """)
    return compile(source, '', 'exec')

class_name = 'C'
new_classbody = make_class_body(class_name)

co_consts = (new_classbody, *rest)
new_code = code.replace(co_consts=co_consts)

print('='*42)
dis.dis(code)
print('='*42)
dis.dis(new_code)
print('='*42)

exec(new_code)

assert C.x == 69

