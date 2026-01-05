#!/usr/bin/env python3

import empyrical
import pandas as pd
from functools import wraps

from alpha import load
from alpha import load_daily
from alpha import load_minute
from alpha import load_simple
from alpha import normalize


class Column(pd.Series):

    @property
    def _constructor(self):
        return Column

    @property
    def _constructor_expanddim(self):
        return Frame


class Frame(pd.DataFrame):

    @property
    def _constructor(self):
        return Frame

    @property
    def _constructor_sliced(self):
        return Column

    def __init__(self, arg, loaders=load_daily):
        if isinstance(arg, self.__class__):
            return
        elif isinstance(arg, pd.DataFrame):
            df = arg
        elif isinstance(arg, pd.Series):
            df = arg
        elif isinstance(arg, str):
            df = loader(arg)
        else:
            df = arg

        super().__init__(df)

    @property
    def ps(self):
        return 42


Frame('SPY')

