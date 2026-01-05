#!/usr/bin/python3

# Kludgey, but fun :)

from functools import wraps
def autosort(method):
    def wrapper(self, *args, **kwargs):
        ret = method(self, *args, **kwargs)
        self.sort()
        return ret
    try:
        wrapper.__dict__ = method.__dict__
    except:
        pass
    wrapper.__name__ = method.__name__
    return wrapper

class sortedlist(list):

    __init__    = autosort(list.__init__)
    __add__     = autosort(list.__add__)
    __mul__     = autosort(list.__add__)
    __iadd__    = autosort(list.__iadd__)
    __imul__    = autosort(list.__imul__)
    insert      = autosort(list.insert)
    append      = autosort(list.append)
    extend      = autosort(list.extend)

    def map(self, f):
        return [f(x) for x in self]

    __setitem__ = lambda *args: exec('raise AttributeError("Nope")')
    reverse     = lambda *args: exec('raise AttributeError("Nope")')

l = sortedlist([6,4,9,2])   # test __init__
print(l)

l.append(7)                 # test append
print(l)

l.insert(0,8)               # test insert
print(l)

l += [5]                    # uses iadd
print(l)
