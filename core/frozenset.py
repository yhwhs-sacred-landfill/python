#!/usr/bin/python3

# Like set(), but immutable

s = {1,2,3}
f = frozenset(s)

print("s.pop() gives: %s" % s.pop())

try:
    print("f.pop() gives: %s" % f.pop())
except:
    print("Frozen sets are immutable, assface")
