#!/usr/bin/env python3

import sys

def exception_handler(type, value, traceback):
    print(f"Caught exception of type {type}, "
          f"value {value}, traceback {traceback}")
    return

sys.excepthook = exception_handler

0/0

