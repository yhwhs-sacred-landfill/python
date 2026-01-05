#!/usr/bin/env python3

import os
import sys
import numpy as np
import pandas as pd
import multiprocessing as mp
import matplotlib.pyplot as plt

import seaborn as sns
sns.set()

from alpha import *

try: mvp
except: mvp = MonetaryVolatilityParity()

start='2020'
spy=load_simple('SPY').loc[start:]
#mvp_df = normalize(mvp.df.loc[start:]); mvp_df *= spy.iloc[0]
tw_raw=mvp.total_weight.loc[start:]
### Downsample the bars

from collections import defaultdict
bags = defaultdict(list)
curr = None
N = 2
for time, weight in tw_raw.iteritems():
    if curr is None or len(bags[curr]) >= N:
        curr = time
    bags[curr].append(weight)

reduced = {time.date() : np.mean(bag) for time, bag in bags.items()}
tw = pd.Series(reduced)
tw.index = pd.to_datetime(tw.index)


fig, (ax1, ax2) = plt.subplots(nrows=2, figsize=(9.00, 6.50))
#ax1.xaxis_date()
#ax2.xaxis_date()

spy.plot(ax=ax1, label='SPY')
#mvp_df.plot(ax=ax1, label='AlphaTrAI All Weather')

(1-tw).plot(ax=ax2, kind='bar', color='g', label='_nolegend_')
#tw.plot(ax=ax2, kind='bar', color='g', label='_nolegend_')

#ax1.legend(loc='lower right')
#ax2.legend(loc='upper right')
ax1.set_ylabel("SPY")
#ax2.set_ylabel("Market Exposure (%)")
ax2.set_ylabel("Cash Allocation (%)")

#ax1.axvline('2020-03-23', linestyle='--', color='k', alpha=0.3)

try:
    top_axis_labels
except NameError:
    top_axis_labels = [t.get_text() for t in ax1.get_xticklabels()].copy()

ax1_data_interval = ax1.xaxis.get_data_interval()
ax2_data_interval = ax2.xaxis.get_data_interval()
ax1_xticks = ax1.get_xticks()
ax2_xticks = ax2.get_xticks()
ax1_ticklabels_text = [t.get_text() for t in ax1.get_xticklabels()]
ax2_ticklabels_text = [t.get_text() for t in ax2.get_xticklabels()]

ax2_xticks = ax2.get_xticks()
xticks = np.linspace(min(ax2_xticks), max(ax2_xticks), len(ax1.get_xticks()))
#xticks = [x + 1.9 for x in xticks]

ax2.set_xticks(xticks)
ax2.set_xticklabels(top_axis_labels)

ax2.set_xticklabels(top_axis_labels, rotation = 30)
fig.suptitle(
    f"AlphaTrAI™ Market Exposure vs SPY",
)
ax1.set_title("Year to date", color = '#444444')
ax1.margins(x=0.1, y=0.1, tight=True)

ax1.margins(x=0.01, tight=True)
ax2.margins(x=0.01, tight=True)

ax2.set_ylim(0.0, 1.0)
ax2.axhline(0.5, linestyle='--', color='k', alpha=0.3, label='50% Allocation')
ax2.legend(loc='upper right')

# clear the top
ax1.set_xticklabels('')
ax1.set_xlabel('')

ax1.grid(False, axis='x')
ax2.grid(False, axis='x')
ax1.grid(True, axis='y')
ax2.grid(True, axis='y')

#ax1.grid(False)
#ax2.grid(False)

fig.subplots_adjust(
    top=0.895,
    bottom=0.2,
    left=0.125,
    right=0.9,
    hspace=0.15,
    wspace=0.2
)

