#!/usr/bin/python3

### Writing your own generators: Just use yield! ###
def infRange(start = 0, step = 1):
    loc = start
    while True:
        yield loc
        loc += step

g = infRange(start = 10, step = 3)
l = [next(g) for i in range(20)]

### Using generator expressions ###
from itertools import count
g = (i**2 for i in count())
l = [next(g) for i in range(10)]
print(l)

g = (i**2 for i in count())
G = (next(g) for i in range(10))
[print(i) for i in G]
