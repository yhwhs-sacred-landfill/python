#!/usr/bin/env python3

"""
    The right way to subclass pandas.
"""

import pandas as pd

class Frame:

    _metadata = []

    def _constructor_constructor(self, type):
        """
        This is the only way to subclass pandas objects
        that satisfies both of the following properties:

        1. derived objects have the correct type.
        2. stored instance attributes are passed to derived objects.

        No one on the internet seems to be aware of this,
        though many places (including the pandas documentation)
        are aware of how to solve problems 1 and 2 separately.

        See pandas/core/generic.py for the implementation of __finalize__.
        """
        class finalizer(type):
            def __new__(cls, *args, **kwds):
                return type(*args, **kwds).__finalize__(self)
        return finalizer

    @property
    def _constructor(self):
        return self._constructor_constructor(self.__class__)

    @property
    def _constructor_sliced(self):
        return self._constructor_constructor(Series)

    @property
    def _constructor_expanddim(self):
        return self._constructor_constructor(DataFrame)

    @property
    def pandas_type(self):
        for cls in self.__class__.mro():
            if cls in (pd.Series, pd.DataFrame):
                return cls
        else:
            raise TypeError(self.__class__)

    def unwrap(self):
        return self.pandas_type(self)


class DataFrame(Frame, pd.DataFrame):
    pass

class Series(Frame, pd.Series):
    pass

Frame._metadata.append('temperature')
df = DataFrame({'a':[1,2,3], 'b':[4,5,6]}, index=['x','y','z'])

assert type(df) == DataFrame
assert type(df.pct_change()) == DataFrame
assert type(df[['a']]) == DataFrame
assert type(df.loc[:]) == DataFrame
assert type(df.groupby('a').apply(lambda x: x)) == DataFrame
assert type(df['a']) == Series
assert type(df['a']+df['b']) == Series
assert type(df.eval('a+b')) == Series
assert type(df.sum(axis=1)) == Series

for value in ('hot', 'cold'):

    df.temperature = value
    ps = df.pct_change()

    assert df.temperature == value
    assert df.pct_change().temperature == value
    assert df[['a']].temperature == value
    assert df.loc[:].temperature == value
    assert df.groupby('a').apply(lambda x: x).temperature == value
    assert df['a'].temperature == value
    assert (df['a']+df['b']).temperature == value
    assert df.eval('a+b').temperature == value
    assert df.sum(axis=1).temperature == value

Frame._metadata.remove('temperature')
assert 'temperature' not in Frame._metadata

