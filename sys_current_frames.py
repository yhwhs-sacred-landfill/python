#!/usr/bin/env python3

import os
import sys
import time
import random
import threading

num_threads = 3

def foo():
    self = threading.current_thread()
    while True:
        time.sleep(0.1)
        value = random.random()

threads = [threading.Thread(target=foo) for n in range(num_threads)]
for t in threads:
    t.start()

while True:
    time.sleep(1)
    for attr, frame in sys._current_frames().items():
        if frame == sys._getframe(): continue
        self = frame.f_locals.get('self', None)
        value = frame.f_locals.get('value', None)
        print(self, value)

