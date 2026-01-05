#!/usr/bin/python3

import os
import sys
import numpy as np
import multiprocessing as mp
import matplotlib.pyplot as plt

# import seaborn as sns
# sns.set()

import scipy.stats
from abc import abstractmethod


class NonstationaryGaussian:

    def __init__(self, initial_mean, initial_cov, velocity=0.01):
        self._dist = scipy.stats.multivariate_normal(
            mean = initial_mean,
            cov = initial_cov,
        )
        self.v = velocity

    @property
    def mean(self):
        return self._dist.mean

    @mean.setter
    def mean(self, mean):
        self._set_dist(mean=mean)

    @property
    def cov(self):
        return self._dist.cov

    @cov.setter
    def cov(self, cov):
        self._set_dist(cov=cov)

    @property
    def dist(self):
        return self._dist

    def _set_dist(self, mean=None, cov=None):
        dist = self.dist
        mean = dist.mean if mean is None else mean
        cov  = dist.cov  if cov  is None else cov
        self._dist = scipy.stats.multivariate_normal(
            mean = mean,
            cov = cov,
        )

    @abstractmethod
    def step(self):
        pass

    def sample(self):
        sample = self.dist.rvs()
        self.step()
        return sample


class AngularGaussian(NonstationaryGaussian):

    def step(self):
        old_x, old_y = self.mean
        old_angle = np.arctan2(old_y, old_x)
        new_angle = (old_angle + self.v) % (2 * np.pi)
        new_x = np.cos(new_angle)
        new_y = np.sin(new_angle)
        new_mean = np.array([new_x, new_y])
        self._set_dist(mean=new_mean)


class BrownianGaussian(NonstationaryGaussian):

    def step(self):
        old_x, old_y = self.mean
        new_x = old_x + np.random.normal(loc=0.0, scale=self.v)
        new_y = old_y # + np.random.normal(loc=0.0, scale=self.v)
        new_mean = np.array([new_x, new_y])
        self._set_dist(mean=new_mean)


from collections import deque

class GravitationalBrownianGaussian(NonstationaryGaussian):

    memory = deque(maxlen = 50)
    shock_size = 10

    def step(self):
        old_x, old_y = self.mean
        self.memory.appendleft(old_x)
        gravity = np.mean(self.memory)
        new_x = \
            old_x + \
            -gravity*np.random.normal(loc=0.0,scale=self.v) + \
            np.random.normal(loc=0.0, scale=self.shock_size*self.v)

        new_y = old_y # + np.random.normal(loc=0.0, scale=self.v)
        new_mean = np.array([new_x, new_y])
        self._set_dist(mean=new_mean)


def main(nonstationarity = 'brownian', num_samples = 10000):

    if nonstationarity == 'angular':
        initial_mean = np.array([1.0, 0.0])
        initial_cov = 0.01*np.eye(2)
        dist = AngularGaussian(initial_mean, initial_cov)
    elif nonstationarity == 'brownian':
        initial_mean = np.array([0.0, 0.0])
        initial_cov = 0.01*np.eye(2)
        dist = BrownianGaussian(initial_mean, initial_cov)
    elif nonstationarity == 'gravitational-brownian':
        initial_mean = np.array([0.0, 0.0])
        initial_cov = 0.01*np.eye(2)
        dist = GravitationalBrownianGaussian(initial_mean, initial_cov)
    else:
        raise ValueError(f"Unknown nonstationarity: {nonstationarity}")

    means = []
    samples = []
    for n in range(num_samples):
        samples.append(dist.sample())
        means.append(dist.mean)

    samples = np.array(samples)
    means = np.array(means)
    return samples

if __name__ == '__main__':

    from jlib import load_ps
    from jlib import load_simple
    from scipy.stats import distributions

    ticker = 'SPY'
    df = load_simple(ticker)
    ps = df.pct_change().iloc[1:]
    num_samples = len(ps)
    nonstationarity = f'market-{ticker}'
    IMAGE_DIR = f'images-{nonstationarity}-ps'
    os.makedirs(IMAGE_DIR, exist_ok=True)
    min_val = np.min(ps.values)
    max_val = np.max(ps.values)


    def mp_plot(k):

        output_path = f'{IMAGE_DIR}/{k:05d}.png'
        if os.path.exists(output_path):
            return

        ax = plt.axes()
        #ax.set_xlim((min_val, max_val))
        ax.set_xlim((-0.05, +0.05))

        psk = ps.iloc[:k]
        xs = np.linspace(-0.07, +0.07, 400)

        # windows = [8, 16, 24, 32, 48, 64, 92, 128]
        windows = list(range(5, 25, 2))
        N = len(windows)
        for n, window in enumerate(windows, start=1):
            data = psk.iloc[-window:]
            params = distributions.cauchy.fit(data)
            dist = distributions.cauchy(*params)
            ax.plot(xs, dist.pdf(xs), color='r', alpha = 1.0 - (n/N))
            #ax.hist(data, bins=10, density=True, color='r', alpha=0.25)

        ax.hist(psk, bins=100, density=True, color='b', alpha=0.5)

        final_date = psk.index[-1].date().isoformat()
        ax.set_title(f'{ticker} until {final_date}')
        plt.savefig(output_path)
        plt.close('all')
        print(f'Saved image: {output_path}')

    with mp.Pool(mp.cpu_count()) as pool:
        pool.map(mp_plot, range(200, num_samples), chunksize=1)


