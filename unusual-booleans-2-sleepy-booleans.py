#!/usr/bin/python3

class SleepyBoolean:

    def __init__(self):
        self.n = 0

    def __bool__(self):
        self.n += 1
        if self.n <= 42:
            return True
        else:
            return False

o = SleepyBoolean()

n = 0
while o:
    print(f"On loop {n}")
    n += 1
