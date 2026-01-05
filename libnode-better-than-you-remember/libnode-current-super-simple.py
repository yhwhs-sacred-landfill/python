#!/usr/bin/python3

import os, sys
import random as R
import functools
from jlib import autodescriptors

@autodescriptors
class Node(float):

    __slots__ = ["_left", "_right"]

    def pr_left(self):  return self._left
    def pr_right(self): return self._right
    def pr_ldist(self): return abs(self - self.left)
    def pr_rdist(self): return abs(self - self.right)
    def dist(self, x):  return abs(self - x)
    def re(self, x):    return 0 if (x == self) else abs(x - self) / x

@autodescriptors
class Nodes(tuple):

    """A sorted numeric tuple with extra intelligence."""

    ###########################################
    ### Methods requiring ordinal structure ###
    ###########################################

    def __new__(cls, items):

        # Reuse the rawitems if we can, so we don't (say) wrap
        # floats recursively to arbitrary depth.
        if not hasattr(items, '__rawitems__'):
            rawitems = tuple(sorted(items))
        else:
            rawitems = items.__rawitems__

        # First, make sure all of the elements are of the same type.
        # This isn't necessary, but if it's not true in practice, I
        # probably fucked up, so I want the code to tell me ASAP.
        rawtypes = {type(item) for item in rawitems}
        assert(len(rawtypes) == 1)
        rawclass = rawtypes.pop()

        # Make a bunch of Node instances
        newitems  = [Node(item) for item in rawitems]

        # Now use our parent to make a tuple (or whatever is ahead 
        # of us in the mro list) out of the newnodes.
        # Store all the old information in case we ever need it.
        self = super().__new__(cls, newitems)
        self.__rawclass__ = rawclass
        self.__rawitems__ = rawitems

        # Link the items together, so they know about their neighbors.
        self[0]._left, self[-1]._right = None, None
        for l,r in self.pairs:
            l._right, r._left = r, l

        return self

    def clone(self):        return type(self)(self)
    def test(self):         assert(self == tuple(sorted(self)))

    # Properties
    def pr_skeleton(self):  return map(self.__rawclass__, self)
    def pr_pairs(self):     return zip(self[:-1], self[1:])
    def pr_min(self):       return self[0]
    def pr_max(self):       return self[-1]
    def pr_inner(self):     return self[1:-1]

    def buddies(self, x):
        """Returns the left and right neighbor nodes to a value x"""
        if x < self.min:    return 2*(self.min,)
        if x > self.max:    return 2*(self.max,)
        if x in self:       return 2*(x,)
        return next((l,r) for l,r in self.pairs if l < x < r)

    def describe(self, x):
        if x < self.min: return -1
        if x > self.max: return +1
        return  0

    ##########################################
    ### Methods requiring metric structure ###
    ##########################################

    # Properties
    def pr_diffs(self): return (pair[1]-pair[0] for pair in self.pairs)
    def pr_means(self): return [(0.5)*(l+r) for l,r in self.pairs]

    def bestnode(self, x):
        """Returns the closest node to a number x"""
        return min(self.buddies(x), key = lambda b: abs(b - x))

    def round(self, n):
        return [round(x,n) for x in self]

    ##########################################
    ### Methods requiring scalar structure ###
    ##########################################

    def re(self, x):
        #if self.describe(x) != 0:
        #    print("Warning, computing nodes.re(x) for x not in range!")
        node = self.bestnode(x)
        if (x == node): return 0
        return abs(x - node) / x

    def res(self, xs):
        return [self.re(x) for x in xs]


# This is just so I can keep the selection code compatabile with the 
# fancier versions of libnodes that I wrote, (which are much too weird 
# and complicated for this particular project.
NodesScalar = Nodes
