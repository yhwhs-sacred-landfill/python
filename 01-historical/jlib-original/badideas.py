#!/usr/bin/python3

import six
import re

class Macro(str):
    """A silly hack to get C-like macros in python."""
    def __call__(self): return eval(self)
    def __repr__(self): return self()
    def __str__(self):  return self()

# Crazy but more robust version
__func__ = Macro("""six.exec_(
"import re, traceback; stack=traceback.extract_stack()") or [
thing[2] for thing,next in zip(stack,stack[1:])
if re.match('__.*__', next[2])][0]""")


def statex(cmd):
    """Use C99-style statement-expression syntax."""
    namespace = {}
    cmd = re.sub(';', '\n', cmd)
    lines = [line.strip(' ') for line in cmd.split('\n') if line]
    for line in lines[:-1]: six.exec_(line, namespace)
    return eval(lines[-1], namespace)

def __test():
    assert(statex("x = 69;x += 1\nx + 7\n\n") == 77)
    assert(statex("n=0\nfor i in range(101):n+=i;n") == 5050)
    assert(statex("sum(range(101))") == 5050)
    assert((lambda: __func__())() == '<lambda>')
    def saymyname(): return __func__()
    assert(saymyname() == 'saymyname')

__test()
del __test

# Export the implementation of __func__, as well as everything else.
__all__ = list(globals().keys()) + ['__func__']

