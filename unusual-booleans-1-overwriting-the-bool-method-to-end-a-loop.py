#!/usr/bin/python3

class O:
    def __bool__(self):
        return True

o = O()

n = 0
while o:
    print(f"On loop {n}")
    n += 1

    if n == 42:
        o.__class__.__bool__ = lambda self: False
