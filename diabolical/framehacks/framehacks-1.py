#!/usr/bin/python3

import sys

def one():
    two()

def two():
    three()

def three():
    num = 0
    frame = sys._getframe(0)
    while frame is not None:
        show_frame(num, frame)
        frame = frame.f_back
        num += 1

def show_frame(num, frame):
    print(frame)
    print(f" * frame     = sys._getframe({num})")
    print(f" * function  = {frame.f_code.co_name}()")
    print(f" * file/line = {frame.f_code.co_filename}:{frame.f_lineno}")
    print()

one()
