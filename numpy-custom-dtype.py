#!/usr/bin/env python3

from alpha import load_minute
import numpy as np


series_dtype = np.dtype([
    ('index', np.int64),
    ('values', np.float64),
])

df = load_minute('SPY')
ix = df.index.values
vs = df.high.values

a = np.zeros(shape=[len(ix)], dtype=series_dtype)
a['index'] = ix
a['values'] = vs


