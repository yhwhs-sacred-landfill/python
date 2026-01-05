#!/usr/bin/env python3

SLEEP_DURATION = 0.2

import time

import magic
magic.install()

k = 0
while k <= 20:
    print(f"Heartbeat {k}")
    time.sleep(SLEEP_DURATION)
    if k == 7:
        continue
    k += 1

print(f"Program finished successfully!")
