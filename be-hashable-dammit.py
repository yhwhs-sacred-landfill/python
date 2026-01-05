#!/usr/bin/env python3

class mydict(dict):
    def __hash__(self):
        return id(self)

class mylist(list):
    def __hash__(self):
        return id(self)

class hashcollision:
    def __init__(self, value, victim):
        self.victim = victim
        self.victim_hash = hash(victim)
        self.value = value

    def __hash__(self):
        return self.victim_hash

    def __repr__(self):
        return f"hashcollision({self.value}, victim={self.victim})"

lst = mylist([1,2,3])
dct = mydict({'a':1, 'b':2, 'c':42})
hc1 = hashcollision('lol', victim=lst)
hc2 = hashcollision('hah', victim=dct)

o = {hc1:'beep', lst:42, dct:69, hc2:'boop'}

assert o[lst] == 42
lst.pop()
assert o[lst] == 42
assert lst in o

assert o[dct] == 69
dct.pop('b')
assert o[dct] == 69
assert dct in o

assert o[hc1] == 'beep'
assert o[hc2] == 'boop'
assert hc1 in o
assert hc2 in o
