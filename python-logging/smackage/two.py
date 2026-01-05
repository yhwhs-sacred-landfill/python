#!/usr/bin/env python3

print('compiling two.py')

import logging
print = logging.getLogger('smackage').debug

def f2():
    print("In f2, you definitely shouldn't see this unless you fiddled with logging.")

