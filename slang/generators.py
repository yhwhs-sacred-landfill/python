#!/usr/bin/env python3

__all__ = [
    'compress',
    'backtrack',
    'collate',
    'events',
]

def compress(iterable, indexes=False, generator=False):

    """ Drops equal adjacent values in an iterable. """

    def get_yield_value(n, item):
        if indexes: yield (n, item)
        else:       yield item

    def dropruns(iterable):
        prev = object()
        for n, item in enumerate(iterable):
            if item != prev:
                yield from get_yield_value(n, item)
                prev = item

    if generator:
        return dropruns(iterable)
    else:
        return [*dropruns(iterable)]


def collate(*iters, inf=float('inf')):

    import numpy as np
    def argmin_and_min(iterable):
        return (np.argmin(iterable), min(iterable))

    iters = [iter(it) for it in iters]
    nexts = [next(it, inf) for it in iters]
    while True:
        if all(nt is inf for nt in nexts):
            return
        i, t = argmin_and_min(nexts)
        yield i, t
        nexts[i] = next(iters[i], inf)


def events(*iters):
    import datetime
    return collate(*iters, inf=datetime.datetime.max)


class backtrack:

    """
        Given a generator, returns a backtrackable version
        of the same generator.

        Inspired by Guido's 2nd article on PEG parsers here.
        https://medium.com/@gvanrossum_83706/building-a-peg-parser-d4869b5958fb
    """

    def __init__(self, gen):
        self.gen = gen
        self.items = []
        self.pos = 0

    def mark(self):
        return self.pos

    def reset(self, pos):
        self.pos = pos

    def __iter__(self):
        return self

    def __next__(self):
        item = self.peek()
        self.pos += 1
        return item

    def peek(self):
        if self.pos == len(self.items):
            self.items.append(next(self.gen))
        return self.items[self.pos]


def test_backtrack():

    import time
    import itertools

    g = backtrack(map(lambda x: x**2, itertools.count()))

    n = 0
    m = 10
    while True:
        v = next(g)
        print(n, v)
        n += 1
        if n > m:
            g.reset(m//2)
            n = 0
            m += 1
        time.sleep(0.01)


if __name__ == '__main__':
    test_backtrack()
