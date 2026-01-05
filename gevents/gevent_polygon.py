#!/usr/bin/env python3

import gevent
import gevent.monkey
gevent.monkey.patch_all()

import json
import requests
import datetime
import pandas as pd

root_url = f"https://api.polygon.io"
api_key = '0pKo4vvAQW8SG4yRjxEiuxJO9rt58FwLZWPBUN',

def get(ticker, resolution='daily', adjustment='unadjusted'):
    timespan = {'daily': 'day'}.get(resolution, resolution)
    unadjusted = {'adjusted':'false', 'unadjusted':'true'}[adjustment]
    multiplier = 1
    from_ = '1990-01-01'
    to = datetime.date.today()
    url = f"{root_url}/v2/aggs/ticker/{ticker}/range/{multiplier}/{timespan}/{from_}/{to}"
    params = dict(
        unadjusted=unadjusted,
        limit=50000,
        apiKey=api_key,
    )
    data = requests.get(url, params=params).content.decode()
    dct = json.loads(data)
    df = pd.DataFrame(dct['results'])
    df.columns.name = ticker
    return df

#def get(url):
#    return requests.get(url).content.decode().strip()

import alpha
tickers = alpha.get_s_and_p_500()
coros = [gevent.spawn(get, ticker) for ticker in tickers]
results = gevent.joinall(coros)
results = [r.get() for r in results]
print(results)

#__import__('IPython').embed()
