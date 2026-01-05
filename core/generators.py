#!/usr/bin/env python

# for : iterator :: while : generator

def step(start=0, step=1):
    position = start
    while True:
        yield position
        position += step

generator = step(start=10, step=3)
generator.next()

# We can also do essentially the same thing, but pass an "end" argument.
import sys
def stepFromTo(start=0, step=1, end=sys.maxint):
    position = start
    while position < end:
        yield position
        position += step

stopper = stepFromTo(start=20, step=8, end=100)

# This is my simplified version of the fancier version in the tutorial.
# It does the same thing, but is harder to read.
def stepFrom(pos=0, step=3):
    while True:
        yield pos
        pos += step

generator = stepFrom(pos=10, step=3)
generator.next()
[generator.next() for i in range(5)]
