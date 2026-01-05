#!/usr/bin/env python3

import dis
import opcode

def int_to_name(code):
    return 

def name_to_int(name):
    return opcode.opmap[name]

class Op:
    def __init__(self, op):
        if isinstance(op, int):
            self.code = op
            self.name = opcode.opname[self.code]
        elif isinstance(op, str):
            self.name = op
            self.code = opcode.opmap[self.name]
        else:
            raise TypeError

    def __repr__(self):
        return f"{self.name}"

    def __eq__(self, other):
        if isinstance(other, int):
            return self.code == other
        if isinstance(other, str):
            return self.name == other
        if isinstance(other, Op):
            return self.name == other.name
        raise TypeError(other, type(other))

class Step(tuple):
    def __new__(cls, op, arg):
        self = tuple.__new__(cls, (Op(op), arg))
        self.op = Op(op)
        self.arg = arg
        return self


class Steps(list):
    def __init__(self, bytecode):
        it = iter(bytecode)
        while True:
            try:
                op = next(it)
            except StopIteration:
                break
            arg = next(it)
            self.append(Step(op, arg))


class Expr:

    def __init__(self, expr):
        if isinstance(expr, str):
            self.code = compile(expr, 'expr', 'eval')
        elif hasattr(code, 'co_code'):
            self.code = expr
        else:
            raise TypeError(type(expr))

        self.names = self.code.co_names
        self.steps = Steps(self.code.co_code)

    def __repr__(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            dis.dis(self.code)
        return buf.getvalue()


### Half thought out broken attempt to transpile python bytecode
### into the lambda calculus, while I had covid.

# ==================================================
# Transpile python bytecode for from the default
# stack based vm model into a lambda calculus model.
# ==================================================

bound_names = collections.deque()
stack = collections.deque()
def eval(expr, steps):
    if not steps:
        return stack
    step, *steps = steps
    op, arg = step
    if op == 'LOAD_NAME':
        name = expr.names[arg]
        bound_names.append(name)
        this = ('lambda', name, eval(expr, steps))
        stack.append(this)
        return eval(expr, steps)
    if op == 'BINARY_POWER':
        a, b = bound_names[-2:]
        return ('body', f"{a}**{b}")
    if op == 'RETURN_VALUE':
        return

def LOAD_NAME(expr, n):
    return 


expr = Expr("x**y + z**3 - 6")
self = expr

step = self.steps[0]
op, arg = step
if op == 'LOAD_NAME':
    LOAD_NAME(self, arg)

