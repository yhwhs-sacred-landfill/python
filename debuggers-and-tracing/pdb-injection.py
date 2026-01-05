#!/usr/bin/env python3

import os
import sys
import time    
import signal
import random

def handle_pdb(sig, frame):
    import pdb
    pdb.Pdb().set_trace(frame)    

def loop():
    n = 0
    d = {}
    while True:
        n += 1
        d[n] = random.choice(['yo', 'mama', 'so', 'fat'])
        f(n)
        print(n, len(d))


signal.signal(signal.SIGUSR1, handle_pdb)
print(os.getpid())
loop()

