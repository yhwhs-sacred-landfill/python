#!/usr/bin/env python3

"""
    Think about this one.
"""

import os
import importlib

def __getattr__(module):
    return importlib.import_module(f'.{module}', __name__)

__path__ = [os.getcwd()]

with open('that.py', 'w') as fp:
    fp.write("print('imported that module')")

from . import that

os.remove('that.py')
