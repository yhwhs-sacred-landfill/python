#!/usr/bin/env python3

import time
import signal

SLEEP_TIME = 5
ALARM_FREQ = 1

def sigalrm_handler(sig, frame):
    print(f"Dreaming for {ALARM_FREQ}s")
    signal.alarm(ALARM_FREQ)

signal.signal(signal.SIGALRM, sigalrm_handler)
signal.alarm(ALARM_FREQ)

while True:
    print(f"Sleeping for {SLEEP_TIME}s")
    time.sleep(SLEEP_TIME)

