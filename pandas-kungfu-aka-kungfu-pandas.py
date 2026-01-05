#!/usr/bin/env python3

import os
import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

CSV_FILE = "eudata.csv"

# (1) iterator dataframe from read_csv

dfi = pd.read_csv(CSV_FILE, iterator = True)
while True:
    try:
        chunk = dfi.get_chunk(size = 3)
        print(chunk)
    except StopIteration:
        break


# (2) iterator dataframe: build chunksize into the iterator

dfi = pd.read_csv(CSV_FILE, iterator = True, chunksize = 4)
for chunk in dfi:
    print(chunk)


# dask: parallel apply
## pip3 install --user dask
## pip3 install --user dask[dataframe]

import dask.dataframe as dd

df = pd.read_csv(CSV_FILE)
ddf = dd.from_pandas(df, npartitions = 5)

def funky(df, col = 'atp'):
    return df[df[col]]

ret = ddf.map_partitions(funky).compute(scheduler = 'processes')

