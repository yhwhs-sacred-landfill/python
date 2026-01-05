#!/usr/bin/python3

import re

class monadiclist:

    _list_type = list

    def __init__(self, objects):
        self._list = self._list_type(objects)

    def map(self, func):
        return self.__class__((func(obj) for obj in self))

    def filter(self, func):
        return self.__class__((obj for obj in self if func(obj)))

    def sort(self, key = None, reverse = False):
        return self.__class__(sorted(self, key = key, reverse = reverse))

    def uniq(self):
        # this check lets us deal with unhashable item types
        if len(self) == 1:
            return self
        return self.__class__(sorted(set(self)))

    def reverse(self):
        return self.__class__(sorted(self, reverse = True))

    def slice(self, a = 0, b = None):
        if b == None: return self.__class__(self[a:])
        else:         return self.__class__(self[a:b])
        
    def grep(self, pattern, flags = 0):
        return self.__class__((obj for obj in self if re.search(str(pattern), str(obj), flags = flags)))


    # NON-MONADIC METHODS

    @property
    def len(self):
        return len(self)

    def only(self):
        # otherwise, try to see if all the items are the same
        uniq = self.uniq()
        num = len(uniq)
        msg = f"method .only() called on object with {num} distinct values"
        opt = "\n" + "\n".join([" * {0}".format(x) for x in uniq])
        if (num != 1):
            raise ValueError(msg + opt)
        return uniq[0]

    # MAGIC METHODS TO STEAL FROM LIST
    def __len__(self): return len(self._list)
    def __str__(self): return str(self._list)
    def __repr__(self): return repr(self._list)
    def __iter__(self): return iter(self._list)
    def __contains__(self, item): return self._list.__contains__(item)
    def __setitem__(self, item, value): self._list.__setitem__(item, value)
    def __getitem__(self, item): return self._list.__getitem__(item)

    def __add__(self, other):
        try:    added = self._list + other._list
        except: added = self._list + other
        return self.__class__(added)

    def __eq__(self, other):
        try:    return self._list == other._list
        except: return self._list == other

    def append(self, item): self._list.append(item)


class packetlist(monadiclist):

    """
    A monadic list, with a few extra methods that make
    use of the fact that each object in the list is a
    set of key-value pairs.
    """

    def __init__(self, packets):
        super().__init__(packets)

    def get(self, key, value = None):
        if value == None: packets = (p for p in self if key in p.keys())
        else:             packets = (p for p in self if p[key] == value)
        return self.__class__(packets)

    # key -> monadiclist
    def get_values(self, key):
        packets = self.get(key)
        return monadiclist((packet[key] for packet in packets))

    def get_value(self, key):
        return self.get_values(key).only()



def _test():
    m = monadiclist([1,2,2,4,4,3,3,4])
    assert m.sort() == [1, 2, 2, 3, 3, 4, 4, 4]
    assert m.uniq() == [1, 2, 3, 4]
    assert m.grep(1).only() == 1

_test()

