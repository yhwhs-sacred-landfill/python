#!/usr/bin/python3

class Type(type):

    def __prepare__(metaclass, name):
        print('__prepare__', metaclass, name)
        dct = type.__prepare__(metaclass, name)
        print('__prepare__', metaclass, name, dct)
        return dct

    def __new__(metaclass, name, bases, dct):
        print('__new__', metaclass, name, bases, dct)
        cls = type.__new__(metaclass, name, bases, dct)
        cls_docstring = dct.get('__doc__', None).strip()
        cls.__doc__ = __import__('textwrap').dedent(cls_docstring)
        return cls

    def __repr__(cls):
        try: return cls.__doc__
        except: return super().__repr__()

class bisectable(metaclass = Type):

    """
    (a : [b]) =>
        getitem :: a -> nat -> b  ::: O(1)
        length  :: a -> nat       ::: O(1)
        el_ord  :: b -> b -> bool ::: O(1)
        sorted  :: a -> a         ::: O(n*log(n))
    """

def bisect(sorted_items, item, lo=0, hi=None):
    if lo < 0:
        raise ValueError(f"lo must be >= 0, but received {lo}.")
    if hi is None:
        hi = len(sorted_items)
    while lo < hi:
        mid = (lo+hi)//2
        if sorted_items[mid] < x:
            lo = mid+1
        else:
            hi = mid
    return 
