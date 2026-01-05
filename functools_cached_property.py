#!/usr/bin/env python3

import alpha
from collections import defaultdict
from functools import cached_property

class set_once_dict(dict):
    def __setitem__(self, item, value):
        if item in self and self[item] != value:
            raise KeyError(f"item {item} already in {self}")
        else:
            super().__setitem__(item, value)

def invert_one_to_many_dict(dct):
    types = set_once_dict()
    for k, vs in dct.items():
        for v in vs:
            types[v] = k
    return dict(types)


class WithData:

    __defaults = {
        'resolution': 'daily',
        'adjusted': True,
        'column': 'close',
    }

    __permitted = {
        'resolution': ('minute', 'daily', 'nightly'),
        'column':     ('open', 'high', 'low', 'close', 'volume'),
        'adjusted':   ('adjusted', 'unadjusted', True, False),
    }

    __remap = {
        True: 'adjusted',
        False: 'unadjusted',
    }

    __arg_value_to_key = invert_one_to_many_dict(__permitted)

    @cached_property
    def _minute_adjusted(self):
        return alpha.load_minute(self, adjusted=True)

    @cached_property
    def _minute_unadjusted(self):
        return alpha.load_minute(self, adjusted=False)

    @cached_property
    def _daily_adjusted(self):
        return alpha.load_daily(self, adjusted=True)

    @cached_property
    def _daily_unadjusted(self):
        return alpha.load_daily(self, adjusted=False)

    @cached_property
    def _nightly_adjusted(self):
        return alpha.load_nightly(self)

    @cached_property
    def _nightly_unadjusted(self):
        return alpha.load_nightly(self)

    #import textwrap
    #for resolution in ('minute', 'daily', 'nightly'):
    #    for adjustment in ('adjusted', 'unadjusted'):
    #        code = textwrap.dedent(f"""
    #            def {resolution}_{adjustment}(self):
    #                return self._{resolution}_{adjustment}
    #        """)
    #        exec(code, locals())
    #del textwrap, adjustment, resolution, code

    def __resolve_args_and_kwds(self, args, kwds):
        opts = set_once_dict(kwds)
        for arg in args:
            if arg not in self.__arg_value_to_key:
                raise ValueError(arg)
            key = self.__arg_value_to_key[arg]
            opts[key] = arg
        return self.__defaults | dict(opts)

    def load_frame(self, *args, **kwds):
        opts = self.__resolve_args_and_kwds(args, kwds)
        resolution = opts['resolution']
        adjustment = opts['adjusted']
        adjustment = self.__remap.get(adjustment, adjustment)
        attr = f"_{resolution}_{adjustment}"
        return getattr(self, attr)

    def load(self, *args, **kwds):
        frame = self.load_frame(*args, **kwds)
        opts = self.__resolve_args_and_kwds(args, kwds)
        return frame[opts['column']].rename(self)

    def load_daily(self, *args, **kwds):
        return self.load_frame(*args, resolution='daily', **kwds)

    def load_minute(self, *args, **kwds):
        return self.load_frame(*args, resolution='minute', **kwds)

    def load_nightly(self, *args, **kwds):
        return self.load_frame(*args, resolution='nightly', **kwds)


class Ticker(str, WithData):
    pass

t = Ticker('SPY')
t.load('open', 'unadjusted')
t.load('volume', 'unadjusted')
t.load('minute')
t.load_nightly()

