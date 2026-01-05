#!/usr/bin/env python3

from module import foo, bar
from spawnlife import spawn

# this works
print(spawn(foo, 42))

# this doesn't
print(spawn(bar, 42))

# this is why spawn says 'fuck it' and just imports the module
