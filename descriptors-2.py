#!/usr/bin/env python3

from collections import defaultdict, deque

class descriptor:

    def __init__(self):
        self._dict = {}
        self._history = defaultdict(lambda: deque(maxlen = 5))

    def __get__(self, obj, typ):
        val = self._dict.get(obj)
        print('__get__', obj, typ, val)
        return val

    def __set__(self, obj, val):
        print('__set__', obj, val)
        self._dict[obj] = val
        self._history[obj].appendleft(val)

    def __delete__(self, obj):
        print('__delete__', obj)
        try:
            del self._dict[obj]
        except:
            pass

        try:
            del self._history[obj]
        except:
            pass

    def __del__(self):
        print('__del__')

class Thing:

    x = descriptor()

    def __init__(self):
        self.x
        self.x = 10

thing = Thing()
thing.x
thing.x = 69
thing.x = 42
thing.x = 11
thing.x = 22
thing.x
del thing.x
thing.x
del thing.x
del descriptor

