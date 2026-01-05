#!/usr/bin/python3

import os, sys, re, glob

# An intelligent square implementation, using the property builtin.
# When we update any feature of the square, all other features that
# depend on it are automatically updated as well. Example: if we change
# the square's area, then its length, and the locations of all its corners
# (except for the lower left corner) change.

class Point:

    def __init__(self, x = 0, y = 0):
        self.x = x
        self.y = y

    def __repr__(self):
        return '(%s, %s)' % (self.x, self.y)


class Square:

    def __init__(self, length, ll=Point()):
        self.length = length
        self.ll = ll

    @property
    def area(self): return (self.length)**2
    @area.setter
    def area(self, area): self.length = (area)**(1/2)

    @property
    def lr(self):
        return Point(self.ll.x + self.length, self.ll.y)
    @lr.setter
    def lr(self, pair): 
        self.ll = Point(pair.x - self.length, pair.y)

    @property
    def tl(self): 
        return Point(self.ll.x, self.ll.y + self.length)
    @tl.setter
    def tl(self, pair): 
        self.ll = Point(pair.x, pair.y - self.length)

    @property
    def tr(self): 
        return Point(self.ll.x+self.length, self.ll.y+self.length)
    @tr.setter
    def tr(self, pair):
        self.ll = Point(pair.x-self.length, pair.y-self.length)
