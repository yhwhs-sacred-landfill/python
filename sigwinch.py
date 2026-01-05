#!/usr/bin/env python3

import os
import time
import signal

def handle(signum, something):
    print('bitches and hoes!', signum, something)

signal.signal(signal.SIGWINCH, handle)

while True:
    time.sleep(5)
    print("You still there?")
