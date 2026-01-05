#!/usr/bin/env python3

from alpha import load_daily, OHLC

class volsdict(dict):
    def __init__(self, getitem):
        self._getitem = getitem

    def __getitem__(self, item):
        try:
            (a, b), w = item, 1
        except:
            (a, b), w = item.split('_')
        finally:
            return lambda df: self._getitem(df, a, b, w)


@volsdict
def volatility_methods(df, a, b, w):
    colmap = {c[0]:c for c in alpha.OHLC}
    a = colmap.get(a, a)
    b = colmap.get(b, b)
    if a == b:
        s = ((df[b].divide(df[a].shift(+1))) - 1)
    else:
        s = (df[b].divide(df[a]) - 1)
    s = s.rename(df.name)
    return Series(s)

df = load_daily('SPY')
for key in ('lc', 'oh', 'lc_3', 'cc'):
    vol = volatility_methods[key]
    vol(df).plot()

