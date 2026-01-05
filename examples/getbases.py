#!/usr/bin/python3

# Get all the base classes of a class
def getbases(cls):
    bases = list(cls.__bases__)
    for base in bases:
        bases += [b for b in getbases(base) if b not in bases]
    return bases

bases       = getbases(C)
basenames   = [c.__name__ for c in bases]
print(basenames)
