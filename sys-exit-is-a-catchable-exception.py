#!/usr/bin/env python3

import os
import sys

class context:

    def __init__(self, n = 0):
        print(f'Initializing context manager with value {n}')
        self.n = n

    def __enter__(self):
        print(f'Entering context manager to produce "as" value for block')
        return f"context {self.n}"

    def __exit__(self, type, value, traceback):
        print(f'Exiting context manager: {type}, {value}, {traceback}')

def exit(type = 'hard'):
    if type == 'soft': sys.exit(0)
    if type == 'hard': os._exit(0)
    raise ValueError(f'Unrecognized exit type: {type}')

with context(10) as a, context(42) as b:
    print(f"In the meat")
    print(f"a is '{a}'")
    print(f"b is '{b}'")
    try:
        exit(type = 'soft')
    except SystemExit:
        print('SystemExit caught. Ignoring.')

print('This will now print')
