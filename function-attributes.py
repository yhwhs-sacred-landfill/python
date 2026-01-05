#!/usr/bin/env python3

import time

def foo(x):
    self = foo
    if getattr(self, 'lastinput', ...) == x:
        return self.lastresult
    else:
        time.sleep(1)
        result = x**2
        self.lastinput = x
        self.lastresult = result
        return result

foo(42)
foo(42)
