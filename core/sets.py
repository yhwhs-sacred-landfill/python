#!/usr/bin/python3

s = {1,2,3}
2 in s                  # True
4 in s                  # False
s.add(4)                # s == {1,2,3,4}
s.difference({3,4,5})   # {1,2}
s.discard(2)            # s == {1,3,4}
s.intersection({1,6,4}) # {1,4}
s.isdisjoint({3,4,5})   # False
s.isdisjoint({5,6,7})   # True
r = s.pop()             # remove & return an arbitrary set element

s = {1,2,3}
s.union({7,8},{11,12})  # {1, 2, 3, 7, 8, 11, 12}
s.update(['a','b','c']) # {1, 2, 3, 'a', 'b', 'c'}

s.remove(2)             # Remove element, error if it's not present
s.discard(2)            # Remove element, do nothing if it's not present

s = {1,2,3,4,5}
s.symmetric_difference({4,5,6,7,8}) # {1,2,3,6,7,8}

s = {1,2,3}
s.issubset({1,2,3,4})   # True
s.issuperset({1,2})     # True
s.issubset({1,2})       # False
s.issuperset({1,2,3,4}) # False

s = {1,2,3,4,5}
s.difference_update({4,5,6,7,8})            # s == {1,2,3}

s = {1,2,3,4,5}
s.intersection_update({4,5,6,7,8})          # s == {4,5}

s = {1,2,3,4,5}
s.symmetric_difference_update({4,5,6,7,8})  # s == {1,2,3,6,7,8}

s = {1,2,3}
t = s.copy()
t.remove(2)
s.difference(t)
