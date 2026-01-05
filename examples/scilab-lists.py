#!/usr/bin/python3

class List(list):
    """Those dangerous but helpful scilab lists"""
    def __getitem__(self, i):
        try:
            return super().__getitem__(i)
        except IndexError:
            return 0

    def __setitem__(self, i, val):
        try:
            super().__setitem__(i, val)
        except IndexError:
            self.extend([0]*(i - len(self)) + [val])

l = List([4,5,6,7,8])
print("print(l) gives: %s" % str(l))
[print("l[%s] == %s" % (i, l[i])) for i in range(10)]
    

l[0] = 69
print("Executing: l[0] = 69")
print("print(l) gives: %s" % str(l))

# Assigning to a nonexistent element works.
# The intermediate elements are simply set to zero.
l[9] = 666
print("Executing: l[9] = 666")
print("print(l) gives: %s" % str(l))

print("len(l) gives: %s" % len(l))
