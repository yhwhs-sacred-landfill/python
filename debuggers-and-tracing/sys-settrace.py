#!/usr/bin/env python3

import os
import re
import sys


def trace_calls(frame, event, arg):
    co = frame.f_code
    func_name = co.co_name
    func_line_no = frame.f_lineno
    func_filename = co.co_filename
    caller = frame.f_back
    caller_line_no = caller.f_lineno
    caller_filename = caller.f_code.co_filename
    if event == 'call':
        print(f'{event}: to {func_name} on line {func_line_no} of '
              f'{func_filename} from line {caller_line_no} of {caller_filename}')
    else:
        print(f"{event}: arg {arg}, frame {frame}")
    return trace_calls

def b():
    x = [1, 2, 3]
    x.pop()
    print('this is some text', file=open('/dev/null', 'w'))
    if x == 3:
        return
    else:
        print('cake')

def a():
    y = 5
    b()
    y = 6

sys.settrace(trace_calls)
a()
