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

    num_samples = 10000
    nonstationarity = 'angular'
    samples = main(nonstationarity=nonstationarity, num_samples=num_samples)
    xs = samples[:,0]
    ys = samples[:,1]
    rs = np.sqrt(xs**2 + ys**2)

    vs = xs

    IMAGE_DIR = f'images-{nonstationarity}-{num_samples}-xs'
    os.makedirs(IMAGE_DIR, exist_ok=True)
    min_val = np.min(vs)
    max_val = np.max(vs)

    def mp_plot(k):
        plt.xlim((min_val, max_val))
        plt.hist(vs[:k], bins=100, density=True)
        output_path = f'{IMAGE_DIR}/{k:05d}.png'
        plt.savefig(output_path)
        plt.close('all')
        print(f'Saved image: {output_path}')

    with mp.Pool(mp.cpu_count()) as pool:
        pool.map(mp_plot, range(100, num_samples, 10))

    sys.exit(0)


