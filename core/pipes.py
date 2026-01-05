#!/usr/bin/python3

# Using the "pipe" syscall
# Note: fdopen is like the "open" syscall.

import os

r, w = os.pipe()

wp = os.fdopen(w, 'w')
wp.write("Beep beep boop!")
wp.close()

rp = os.fdopen(r, 'r')
s = rp.read()
rp.close()

print(s)
