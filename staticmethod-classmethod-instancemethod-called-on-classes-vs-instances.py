#!/usr/bin/env python3

class C:

    @staticmethod
    def staticy(x):
        print(f"In staticy.")
        return x**2

    @classmethod
    def classy(cls, x):
        print(f"In classy, cls={cls}, x={x}")
        return x**2

    def instancey(self, x):
        print(f"In instancey, self={self}, x={x}")
        return x**2

c = C()

C.staticy(42)
C.classy(42)
C.instancey(c, 42)

c.staticy(42)
c.classy(42)
c.instancey(42)
