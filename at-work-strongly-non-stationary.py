#!/usr/bin/python3

import os
import sys
import glob
import numpy as np
import pandas as pd
import multiprocessing as mp
import matplotlib.pyplot as plt

from collections import deque
from collections import defaultdict

class NonStationaryDistribution:

    def __init__(self,  p = 0.5,
                        short_buffer_len = 17,
                        long_buffer_len = 103,
                        nonstationarity = 0.5,
                        long_term_weight = 0.5,
                        bias_prob = 0.000):

        self.p = p
        self.short_buffer_len = short_buffer_len
        self.long_buffer_len = long_buffer_len
        self.nonstationarity = nonstationarity # nonstationarity: how strongly f pulls p to (1 - f)
        self.long_term_weight = long_term_weight
        self.bias_prob = bias_prob
        self.buffers = {
            'short': deque([], maxlen = self.short_buffer_len),
            'long':  deque([], maxlen = self.long_buffer_len)
        }
        self.p_min = 0.0
        self.p_max = 1.0

    def frequency(self, key):
        return np.mean(self.buffers[key])

    def generate_probability(self):
        a = self.nonstationarity
        b = self.long_term_weight
        f_short = self.frequency('short')
        f_long = self.frequency('long')
        p = self.p
        raw_p = (1-a)*(p) + a*(b*(f_long) + (1-b)*(1-f_short))
        return np.clip(raw_p, self.p_min, self.p_max)


    def sample(self):

        sample = self.sample_binomial()

        for key in self.buffers:
            self.buffers[key].appendleft(sample)

        if len(self.buffers['long']) >= 5:
            self.p = self.generate_probability()

        return sample


    def sample_binomial(self):
        sample = np.random.binomial(n = 1, p = self.p + self.bias_prob)  - (1/2)
        return sample


strong_nonstationary_dist = NonStationaryDistribution(p = 0.5, nonstationarity = 0.90)
medium_nonstationary_dist = NonStationaryDistribution(p = 0.5, nonstationarity = 0.50)
weak_nonstationary_dist   = NonStationaryDistribution(p = 0.5, nonstationarity = 0.10)
fully_stationary_dist     = NonStationaryDistribution(p = 0.5, nonstationarity = 0.00)

distributions = {
    'stationary': fully_stationary_dist,
    'weak_nonstationary': weak_nonstationary_dist,
    'medium_nonstationary': medium_nonstationary_dist,
    'strong_nonstationary': strong_nonstationary_dist,
}

samp_histories = defaultdict(list)
prob_histories = defaultdict(list)

for n in range(20000):

    for name, dist in distributions.items():

        sample = dist.sample()

        samp_histories[name].append(sample)
        prob_histories[name].append(dist.p)

        print(f"Round {n:05d}: Got {sample} from {name} (p = {dist.p:.02f}).")


samp_df = pd.DataFrame(samp_histories)
prob_df = pd.DataFrame(prob_histories)

fig, axes = plt.subplots(ncols = 2)
samp_df.cumsum().plot(ax = axes[0])
prob_df.rolling(100).mean().plot(ax = axes[1])
plt.show()

