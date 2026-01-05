#!/usr/bin/python3

tokens = {}

class MetaDict(dict):

    def __init__(self, *args, **kwargs):
        self._late_bound = {}
        super().__init__(*args, **kwargs)
        self._most_recent_failed = False

    def __getitem__(self, item):
        print('meta getitem:', item)    

        try:
            return self._late_bound[item]
        except:
            pass

        try:
            return super().__getitem__(item)
        except:
            self._most_recent_failed = True
            return object()

    def __setitem__(self, item, value):
        print('meta setitem:', item, value)

        if self._most_recent_failed:
            self._most_recent_failed = False
            return None
        else:
            self._late_bound[item] = value
            return super().__setitem__(item, value)

class Meta(type):

    @classmethod
    def __prepare__(meta, name, bases):
        print('prepare:', meta, name, bases)
        dct = MetaDict()
        return dct

    def __new__(meta, name, bases, attributes):
        print('new:', meta, name, bases, attributes)
        cls = super().__new__(meta, name, bases, attributes)
        cls = super().__new__(meta, name, bases, attributes)
        print('new:', meta, name, bases, attributes)
        __import__('IPython').embed()
        return cls

class Class(metaclass = Meta):

    attributes = { ONE, TWO, THREE }

    ONE = 1
    TWO = 2
    THREE = 3


# we now want to do a 2nd pass in the metaclass
# and rewrite the class objec using the symbol table.
print(Class.attributes)

