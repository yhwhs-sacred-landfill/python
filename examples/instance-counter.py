#!/usr/bin/python3

class C:

    def __new__(cls):
        # A silly one-line way to keep track of the number of instances
        setattr(cls, 'num', getattr(cls, 'num') + 1) \
            if hasattr(cls, 'num') else setattr(cls, 'num', 0)
        return object.__new__(cls)

    def __init__(self):
        self.game = "cockfighting"

c = C(); print(c.num)
d = C(); print(d.num)
e = C(); print(e.num)
f = C(); print(f.num)

