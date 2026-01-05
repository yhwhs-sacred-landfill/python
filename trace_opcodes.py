#!/usr/bin/python3

import re
import sys
import dis

global INSTRUCTION_NUM
INSTRUCTION_NUM = 0

def frame_to_instructions(frame):
    bytecode = dis.Bytecode(frame.f_code)
    instruction_lines = re.findall("[0-9]+ [A-Z_]+", bytecode.dis())
    instructions = dict(line.split(' ') for line in instruction_lines)
    instructions = {int(k) : v for k,v in instructions.items()}
    return instructions

TRACE_INTO = ['f', 'g']

def trace_lines(frame, event, arg):
    global INSTRUCTION_NUM
    lineno = frame.f_lineno
    co = frame.f_code
    func_name = co.co_name
    if event == 'opcode':
        instructions = frame_to_instructions(frame)
        current_opcode = instructions[frame.f_lasti]
        I_N = INSTRUCTION_NUM
        print(f"{I_N}: tracing {func_name}:{lineno}: opcode", current_opcode)
        INSTRUCTION_NUM += 1
    if func_name in TRACE_INTO:
        return trace_lines
    else:
        return

def trace_calls(frame, event, arg):
    frame.f_trace_opcodes = True
    lineno = frame.f_lineno
    co = frame.f_code
    func_name = co.co_name
    print(f"tracing {func_name}:{lineno}: event: {event}, arg: {arg}")
    if func_name in TRACE_INTO:
        return trace_lines
    else:
        frame.f_trace_opcodes = False
        return

def g():
    print(f"Entering g()")
    x = 0
    for n in range(10):
        x += n**2
    print(f"Exiting g()")

def f():
    print(f"Entering f()")
    g()
    print(f"Exiting f()")

sys.settrace(trace_calls)
f()
