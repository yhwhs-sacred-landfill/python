#!/usr/bin/env python3

import empyrical
import pandas as pd
from functools import wraps

from alpha import load_daily
from alpha import load_simple
from alpha import normalize


class Monadic(type):

    def __new__(mcls, name, bases, dct):

        def monadify_method(old_method):
            @wraps(old_method)
            def new_method(self, *args, **kwargs):
                ret = old_method(self, *args, **kwargs)
                if isinstance(ret, bases):
                    return cls(ret)
                else:
                    return ret
            return new_method

        def monadify_property(old_property):
            @property
            @wraps(old_property)
            def new_property(self):
                ret = old_property.fget(self)
                if isinstance(ret, bases):
                    return cls(ret)
                else:
                    return ret
            return new_property

        for key, val in dct.items():
            if callable(val):
                dct[key] = monadify_method(val)
            elif isinstance(val, property):
                dct[key] = monadify_property(val)

        cls = super().__new__(mcls, name, bases, dct)

        return cls


class _LocIndexer(pd.core.indexing._LocIndexer):

    """ monadic `.loc` implementation """

    def __init__(self, name, obj):
        super().__init__(name, obj)
        self._type = type(obj)

    def __getitem__(self, *args):
        return self._type(super().__getitem__(*args))


class Ticker(pd.Series, metaclass=Monadic):


    def __init__(self, arg=None, column='close'):

        if isinstance(arg, pd.Series):
            s = arg
            attrs = s.attrs.copy()
        elif isinstance(arg, pd.DataFrame) and len(arg.columns) == 1:
            [name] = arg.columns
            s = arg[name]
            s = s.rename(name)
            attrs = s.attrs.copy()
        elif isinstance(arg, str):
            s = load_simple(arg, column=column).rename(arg)
            attrs = {'raw': s, 'name': arg}
        else:
            raise TypeError(arg)

        super().__init__(s)

        self.column = column
        self.attrs.update(attrs) # carry over pandas attrs on the object that was passed in

    def is_ps(self):
        return self.attrs.get('is_ps', False)

    @property
    def df(self):
        if not self.is_ps(): return self
        s = normalize((1 + self).cumprod())
        s.attrs['is_ps'] = False
        return self.__class__(s).unnormalize()

    @property
    def ps(self):
        if self.is_ps(): return self
        ps = self.pct_change()
        ps.iloc[:1].fillna(0.0, inplace=True) # fillna only in first slot
        ps.attrs['is_ps'] = True
        return ps

    @property
    def loc(self):
        return _LocIndexer("loc", self)

    def pct_change(self):
        ps = super().pct_change()
        ps.attrs['is_ps'] = True
        return ps

    def normalize(self):
        return normalize(self.df)

    def unnormalize(self):
        try:
            normed = normalize(self.df)
            raw_df = self.attrs['raw']
            earliest_date_in_normed_df = normed.index[0]
            matching_value_in_raw_df   = raw_df.loc[earliest_date_in_normed_df]
            return (matching_value_in_raw_df * normed)
        except:
            raise Exception(f"Could not unnormalize:", self)

    def metric(self, metric_name, benchmark='SPY', start_date=None, end_date=None):

        strategy_ps = self.ps.loc[start_date:end_date]

        if metric_name in self._METRIC_ABBREVIATIONS:
            metric_name = self._METRIC_ABBREVIATIONS[metric_name]
            metric_func = getattr(empyrical, metric_name)

        elif metric_name in ('alpha', 'beta', 'alpha_beta'):

            # the 'column' kwarg is used for computation of beta and alpha,
            # in case a strategy uses open to open.
            benchmark_df = load_daily(benchmark)[self.column].rename(benchmark)

            benchmark_ps = benchmark_df.pct_change()
            PS = pd.concat([strategy_ps, benchmark_ps], axis=1).dropna()
            PS.columns = ('strategy', benchmark)
            benchmark_ps = PS[benchmark]
            metric_func_raw = getattr(empyrical, metric_name)
            metric_func = lambda ps: metric_func_raw(ps, benchmark_ps)

        else:
            raise ValueError(f"Unrecognized metric: {metric_name}")

        return metric_func(strategy_ps)

    def roi(self, **kwargs):
        return self.metric('roi', **kwargs)

    def mdd(self, **kwargs):
        return self.metric('mdd', **kwargs)

    def alpha(self, **kwargs):
        return self.metric('alpha', **kwargs)

    def beta(self, **kwargs):
        return self.metric('beta', **kwargs)

    def sharpe(self, **kwargs):
        return self.metric('sharpe', **kwargs)

    def sortino(self, **kwargs):
        return self.metric('sortino', **kwargs)

    def stability(self, **kwargs):
        return self.metric('stability', **kwargs)

    def plot(self, start_date=None, end_date=None, name=None, label=None, *args, **kwargs):

        # use the kwarg if provided, else try to get self.name, else use the string 'Strategy'
        if name is None:
            try: name = getattr(self, 'name')
            except: name = self.__class__.__name__

        # be explicit about how volatility is computed if a method is provided
        if hasattr(self, 'method') and not re.search(f'[(]{self.method}[)]', name):
            name = f"{name} ({self.method})"

        df = normalize(self.df.loc[start_date:end_date])

        if label is None and 'label' not in kwargs:
            metrics = self.format_metrics(start_date=start_date, end_date=end_date)
            kwargs['label'] = f"{name}: {metrics}"

        df.plot(*args, **kwargs)
        plt.legend()


    def format_metrics(self, metrics=None, start_date=None, end_date=None):
        if metrics is None:
            metrics = ('roi', 'mdd', 'alpha', 'beta', 'sharpe')
        metric_strings = []
        for metric_name in metrics:
            metric_value = getattr(self, metric_name)(start_date=start_date, end_date=end_date)
            metric_strings.append(f"{metric_name} = {metric_value:.2f}")
        formatted_metrics = ', '.join(metric_strings)
        return formatted_metrics

    _METRIC_ABBREVIATIONS = {
        'roi': 'annual_return',
        'mdd': 'max_drawdown',
        'sharpe': 'sharpe_ratio',
        'sortino': 'sortino_ratio',
        'stability': 'stability_of_timeseries',
    }


if __name__ == '__main__':

    t = Ticker('SPY')
    a = t.ps
    b = t.df

    # instances are "ps aware"
    assert a.is_ps() == True
    assert b.is_ps() == False

    # the 'ps' and 'df' properties preserve the subtype
    assert type(t.ps) == Ticker
    assert type(t.df) == Ticker

    # the 'ps' and 'df' properties are idempotent, so we can't mess up and cumprod or pct_change twice
    assert np.allclose(t.ps, a.ps)
    assert np.allclose(t.df, a.df)

    # normalize works, and is "ps aware"
    print(t.normalize())
    assert np.allclose(t.normalize(), a.normalize())
    assert np.allclose(t.normalize(), b.normalize())

    # slicing is monadic (i.e., the type is closed under composition with slicing)
    s = load_simple('SPY')
    slice_then_wrap = Ticker(s.loc['2000':])
    wrap_then_slice = Ticker(s).loc['2000':]
    assert all(slice_then_wrap == wrap_then_slice)

    # unnormalize previously normalized tickers, even after slicing
    t1 = t.normalize()
    t2 = t1.loc['2020':]
    t0 = t2.unnormalize()
    assert np.allclose(t0, t.loc['2020':])

    # all forms of the object support the original plotting interface and strategy metrics
    a.plot()
    b.plot()
    t.plot()

