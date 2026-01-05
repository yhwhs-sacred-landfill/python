#!/usr/bin/env python3

import sys

@property
def _func(self):
    return self.secret

def __getattr__(attr):
    obj = getattr(self, f"_{attr}", None)
    if obj is not None and hasattr(obj, '__get__'):
        return obj.__get__(self)
    else:
        return getattr(self, attr)

secret = 42

self = sys.modules[__name__]

# now from a repl, run:
#
# import module_level_descriptors
# module_level_descriptors.func
