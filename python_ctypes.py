#!/usr/bin/python3

import os
import time
import signal
import ctypes
from ctypes import *

libc = ctypes.cdll.LoadLibrary('libc.so.6')

malloc = libc.malloc
malloc.restype = c_char_p
BUFSIZE = 1024
buffer = c_char_p(libc.malloc(BUFSIZE))


prefix = c_char_p(b"Oh lord ")
suffix = c_char_p(b"no...")
libc.sprintf(buffer, b"%s %s", prefix, suffix)
libc.printf(b"%s\n", buffer)

initial_length = libc.strlen(buffer)
n = initial_length
while n < BUFSIZE:
    libc.strcat(buffer, b'\xff')
    print(f"Buffer length is now {n}, max size is {BUFSIZE}")
    n += 1
    time.sleep(0.02)

libc.exit(0)

