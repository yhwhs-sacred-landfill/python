#!/usr/bin/python3

### Nicest constructor syntax
d = dict(a=1, b=2)
d = dict(a=1, b=2, f=lambda x: x**2)

### The more common way to build dictionaries
d = {'a':1, 'b':2}
d = {'a':1, 'b':2, 'f':lambda x: x**2}

### Some useful dictionary methods

d.keys()
d.values()
d.items()
d.clear()               # set d = {}

d.setdefault('c',3)     # set d[key] = val, since 'c' isn't in d.keys()
d.setdefault('a',5)     # does nothing, since 'a' is already in d.keys()

d.get("a")              # same as d["a"]

dict.fromkeys([5,6,7])  # {5: None, 6: None, 7: None}

val = d.pop('key')      # removes 'key' from dict. Returns val.

kv  = d.popitem()       # remove & return *some* (k,v) pair as a 2-tuple

# d.copy
d = dict(x=1, y=2, z=3)
e = d.copy()
e.pop('x')      # e is now dict(y=2, z=3). d is unchanged.


# d.update(dict-or-iterable)
D = dict(a=1, b=2)
E = dict(c=3, d=4)
D.update(E)             # D becomes {'a': 1, 'b': 2, 'c': 3, 'd': 4}
del D, E
D = dict(a=1, b=2)
E = [('c', 3), ('d', 4)]
D.update(E)             # D becomes {'a': 1, 'b': 2, 'c': 3, 'd': 4}

