#!/usr/bin/env python3

import pandas as pd

#############

class DF1(pd.DataFrame):

    _metadata = ['temperature']

    @property
    def _constructor(self):
        def finalizer(*args, **kwds):
            obj = self.__class__(*args, **kwds) # __init__
            obj = obj.__finalize__(self)        # __finalize__
            return obj
        return finalizer

    @property
    def _constructor_sliced(self):
        return S1

    def pct_change(self):
        return super().pct_change()

class S1(pd.Series):

    @property
    def _constructor_expanddim(self):
        return DF1

#############

class DF2(pd.DataFrame):

    _metadata = ['temperature']

    @property
    def _constructor(self):
        return DF2

    @property
    def _constructor_sliced(self):
        return S2

    def pct_change(self):
        return super().pct_change()

class S2(pd.Series):

    @property
    def _constructor_expanddim(self):
        return DF2

#############

class DF3(pd.DataFrame):

    _metadata = ['temperature']

    @property
    def _constructor(self):
        return DF3

    @property
    def _constructor_sliced(self):
        return S3

    def pct_change(self):
        return super().pct_change()

class S3(pd.Series):

    @property
    def _constructor_expanddim(self):
        return DF3

#############

class Frame4:

    @property
    def _constructor(self):
        return self.__class__

class DF4(Frame4, pd.DataFrame):

    _metadata = ['temperature']

    @property
    def _constructor_sliced(self):
        return S4

    def pct_change(self):
        return super().pct_change()

class S4(pd.Series):

    @property
    def _constructor_expanddim(self):
        return DF4

#############

class Frame5:

    @property
    def _constructor(self):
        def finalizer(*args, **kwds):
            obj = self.__class__(*args, **kwds) # __init__
            obj = obj.__finalize__(self)        # __finalize__
            return obj
        return finalizer

class DF5(Frame5, pd.DataFrame):

    _metadata = ['temperature']

    @property
    def _constructor_sliced(self):
        return S5

    def pct_change(self):
        return super().pct_change()

class S5(pd.Series):

    @property
    def _constructor_expanddim(self):
        return DF5

#############

class Frame6:

    @property
    def _constructor(self):
        def finalizer(*args, **kwds):
            obj = self.__class__(*args, **kwds) # __init__
            obj = obj.__finalize__(self)        # __finalize__
            return obj
        return finalizer

class DF6(Frame6, pd.DataFrame):

    _metadata = ['temperature']

    @property
    def _constructor_sliced(self):
        return S6

    def pct_change(self):
        return super().pct_change()

class S6(pd.Series):

    @property
    def _constructor_expanddim(self):
        return DF6

#############

from alpha import WithOps
from pandas.core.computation.ops import is_scalar

class Frame7:

    @property
    def _constructor(self):
        def finalizer(*args, **kwds):
            obj = self.__class__(*args, **kwds) # __init__
            obj = obj.__finalize__(self)        # __finalize__
            return obj
        return finalizer

    @property
    def pandas_type(self):
        for cls in self.__class__.mro():
            if cls in (pd.Series, pd.DataFrame):
                return cls
        else:
            raise TypeError(self.__class__)

    def unwrap(self):
        return self.pandas_type(self)


class Timeseries7(WithOps, Frame7):

    @classmethod
    def _pre_op(cls, obj):
        try:
            return obj.unwrap()
        except:
            return obj

    @classmethod
    def _post_arithmetic_op(cls, output, op_name, self, other):
        if is_scalar(output):
            return output
        try:
            if pd.isna(output[:2]).all():
                output = output.dropna()
        except:
            pass
        return cls(output)

class DF7(Timeseries7, pd.DataFrame):

    _metadata = ['temperature']

    @property
    def _constructor_sliced(self):
        return S7

    def pct_change(self):
        return super().pct_change()

class S7(Timeseries7, pd.Series):

    @property
    def _constructor_expanddim(self):
        return DF7

DF7._add_arithmetic_ops()
S7._add_arithmetic_ops()

#############

class Frame8:

    @property
    def _constructor(self):
        def finalizer(*args, **kwds):
            obj = self.__class__(*args, **kwds) # __init__
            obj = obj.__finalize__(self)        # __finalize__
            return obj
        return finalizer


class Timeseries8(Frame8):

    def pct_change(self):
        return super().pct_change()


class DF8(Timeseries8, pd.DataFrame):

    _metadata = ['temperature']

    @property
    def _constructor_sliced(self):
        return S8


class S8(Timeseries8, pd.Series):

    @property
    def _constructor_expanddim(self):
        return DF8


#############

class Frame9:
    @property
    def _constructor(self):
        def finalizer(*args, **kwds):
            obj = self.__class__(*args, **kwds) # __init__
            obj = obj.__finalize__(self)        # __finalize__
            return obj
        return finalizer

class Timeseries9(Frame9):

    _metadata = ['temperature']

    def pct_change(self):
        return super().pct_change()


class DF9(Timeseries9, pd.DataFrame):

    @property
    def _constructor_sliced(self):
        return S9

class S9(Timeseries9, pd.Series):

    @property
    def _constructor_expanddim(self):
        return DF9

#############

class Frame10:
    @property
    def _constructor(self):
        class finalizer(type(self)):
            def __init__(obj, *args, **kwds):
                super().__init__(*args, **kwds) # __init__
                obj.__finalize__(self)    # __finalize__
        return finalizer

class Timeseries10(Frame10):

    _metadata = ['temperature']

    def pct_change(self):
        return super().pct_change()


class DF10(Timeseries10, pd.DataFrame):

    @property
    def _constructor_sliced(self):
        return S10

class S10(Timeseries10, pd.Series):

    @property
    def _constructor_expanddim(self):
        return DF10

#############

from functools import partial

class Frame11:
    @property
    def _constructor(self):
        return partial(self.__class__, parent=self)

    def __init__(self, *args, parent=None, **kwds):
        super().__init__(*args, **kwds)
        if parent is not None:
            self.__finalize__(parent)

class Timeseries11(Frame11):

    _metadata = ['temperature']

    def pct_change(self):
        return super().pct_change()


class DF11(Timeseries11, pd.DataFrame):

    @property
    def _constructor_sliced(self):
        return S11

class S11(Timeseries11, pd.Series):

    @property
    def _constructor_expanddim(self):
        return DF11

#############

class Frame12:
    @property
    def _constructor(self):
        def __init__(obj, *args, **kwds):
            super().__init__(*args, **kwds)
            obj.__finalize__(self)
        clsname = f"Fake{self.__class__.__name__}"
        bases = (self.__class__,)
        attrs = {'__init__': __init__}
        return type(clsname, bases, attrs)


class Timeseries12(Frame12):

    _metadata = ['temperature']

    def pct_change(self):
        return super().pct_change()


class DF12(Timeseries12, pd.DataFrame):

    @property
    def _constructor_sliced(self):
        return S12

class S12(Timeseries12, pd.Series):

    @property
    def _constructor_expanddim(self):
        return DF12

#############

class Frame13:

    @property
    def _constructor(self):
        class finalizer(type(self)):
            def __new__(cls, *args, **kwds):
                obj = self.__class__(*args, **kwds) # __init__
                obj = obj.__finalize__(self)        # __finalize__
                return obj
        return finalizer

    _metadata = ['temperature']

    def pct_change(self):
        return super().pct_change()

class DF13(Frame13, pd.DataFrame):

    @property
    def _constructor_sliced(self):
        return S13

class S13(Frame13, pd.Series):

    @property
    def _constructor_expanddim(self):
        return DF13

#############

from functools import lru_cache

class Frame14:

    _metadata = ['temperature']

    @property
    def _constructor(self):
        """
        This is THE ONLY way to subclass pandas objects
        that satisfies both of the following properties:
        1. derived objects have the correct (sliced or expanded) type.
        2. stored instance attributes are passed to derived objects.

        No one on the internet seems to be aware of this,
        though many places (including the pandas documentation)
        is aware of how to solve problems 1 and 2 separately.
        """
        class finalizer(type(self)):
            def __new__(cls, *args, **kwds):
                obj = self.__class__(*args, **kwds) # __init__
                obj = obj.__finalize__(self)        # __finalize__
                return obj
        return finalizer

    def pct_change(self):
        return super().pct_change()

class DF14(Frame14, pd.DataFrame):

    @property
    def _constructor_sliced(self):
        return S14

class S14(Frame14, pd.Series):

    @property
    def _constructor_expanddim(self):
        return DF14

#############

def constructor_constructor(type, self):
    """
    This is THE ONLY way to subclass pandas objects
    that satisfies both of the following properties:

    1. derived objects have the correct (sliced or expanded) type.
    2. stored instance attributes are passed to derived objects.

    No one on the internet seems to be aware of this,
    though many places (including the pandas documentation)
    are aware of how to solve problems 1 and 2 separately.
    """
    class finalizer(type):
        def __new__(cls, *args, **kwds):
            obj = type(*args, **kwds)    # __init__
            obj = obj.__finalize__(self) # __finalize__
            return obj
    return finalizer


class Frame15:

    _metadata = ['temperature']

    @property
    def _constructor(self):
        return constructor_constructor(self.__class__, self)

    @property
    def _constructor_sliced(self):
        return constructor_constructor(S15, self)

    @property
    def _constructor_expanddim(self):
        return constructor_constructor(DF15, self)

    def pct_change(self):
        return super().pct_change()

class DF15(Frame15, pd.DataFrame):
    pass

class S15(Frame15, pd.Series):
    pass

#############


class Frame16:

    _metadata = ['temperature']

    def _constructor_constructor(self, type):
        """
        This is THE ONLY way to subclass pandas objects
        that satisfies both of the following properties:

        1. derived objects have the correct (sliced or expanded) type.
        2. stored instance attributes are passed to derived objects.

        No one on the internet seems to be aware of this,
        though many places (including the pandas documentation)
        are aware of how to solve problems 1 and 2 separately.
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
        return self._constructor_constructor(S16)

    @property
    def _constructor_expanddim(self):
        return self._constructor_constructor(DF16)

    def pct_change(self):
        return super().pct_change()

class DF16(Frame16, pd.DataFrame):
    pass

class S16(Frame16, pd.Series):
    pass

#############

from collections import deque

class Frame17:

    _metadata = ['temperature']
    _parents = deque([])

    @property
    def _constructor(self):
        self._parents.appendleft(self)
        return self.__class__

    @property
    def _constructor_sliced(self):
        self._parents.appendleft(self)
        return S17

    @property
    def _constructor_expanddim(self):
        return DF17

    def __init__(self, *args, **kwds):
        super().__init__(*args, **kwds)
        if len(cls._parents) > 0:
            self.__finalize__(cls._parents.popleft())

    def pct_change(self):
        return super().pct_change()

class DF17(Frame17, pd.DataFrame):
    pass

class S17(Frame17, pd.Series):
    pass

#############

# TODO:
# 1. Remove withops and _add_arithmetic_methods.
# 2. 

print('='*42)

from colors import red, green, blue, white, yellow

type_commands = [
    "type(df)",
    "type(df.pct_change())",
    "type(df['a'])",
    "type(df['a']+df['b'])",
    "type(df.eval('a+b'))",
    "type(df.sum(axis=1))",
    "type(df.groupby('a').apply(lambda x: x))",
]

value_commands = [
    "df.temperature",
    "df.pct_change().temperature",
    "df['a'].temperature",
    "(df['a']+df['b']).temperature",
    "df.eval('a+b').temperature",
    "df.sum(axis=1).temperature",
    "df.groupby('a').apply(lambda x: x).temperature"
]

ways_to_use_pandas = [
    DF1, DF2, DF3, DF4, DF5,
    DF6, DF7, DF8, DF9, DF10,
    DF11, DF12, DF13, DF14, DF15,
    DF16, DF17,
]

for n, cls in enumerate(ways_to_use_pandas, start=1):
    df = cls({'a':[1,2,3], 'b':[4,5,6]}, index=['x','y','z'])
    df.temperature = blue('cool')
    ps = df.pct_change()

    for type_command in type_commands:
        try:
            ty = eval(type_command)
        except Exception as e:
            print(type_command, red(str(e)))
        else:
            print(type_command, ty.__name__)

    for value_command in value_commands:
        try:
            val = eval(value_command)
        except Exception as e:
            print(value_command, red(str(e)))
        else:
            print(value_command, val)

    print('='*42)


#df.eval('a+b')
