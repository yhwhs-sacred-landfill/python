#!/usr/bin/python3

import os
import numpy as np
import multiprocessing as mp
import matplotlib.pyplot as plt
import seaborn as sns
sns.set()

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


def main():

    #nonstationarity = 'brownian'
    nonstationarity = 'angular'

    IMAGE_DIR = f'images-{nonstationarity}'
    os.makedirs(IMAGE_DIR, exist_ok = True)

    if nonstationarity == 'angular':
        initial_mean = np.array([1.0, 0.0])
        initial_cov = 0.01*np.eye(2)
        dist = AngularGaussian(initial_mean, initial_cov)
    elif nonstationarity == 'brownian':
        initial_mean = np.array([0.0, 0.0])
        initial_cov = 0.01*np.eye(2)
        dist = BrownianGaussian(initial_mean, initial_cov)
    else:
        raise ValueError(f"Unknown nonstationarity: {nonstationarity}")

    means = []
    samples = []
    N = int(2*np.pi/dist.v)
    for n in range(N):
        samples.append(dist.sample())
        means.append(dist.mean)

    samples = np.array(samples)
    means = np.array(means)
    xs = samples[:,0]
    ys = samples[:,1]

    cmap = plt.cm.get_cmap('hsv', N)

    n = 0
    step = 1

    SCALE = 1.1
    xlim = (SCALE*np.min(xs), SCALE*np.max(xs))
    ylim = (SCALE*np.min(ys), SCALE*np.max(ys))

    moving_average_windows = list(range(5, 100, 10))

    for k in range(1, N, step):

        plt.xlim(xlim)
        plt.ylim(ylim)

        plt.scatter(
            xs[:k],
            ys[:k],
            c=[cmap(x) for x in range(k)],
            alpha=0.8,
        )

        for i, window in enumerate(moving_average_windows, start=1):
            plt.scatter(
                np.nanmean(xs[:k][-window:]),
                np.nanmean(ys[:k][-window:]),
                c = 'k',
                s = 5*i,
                alpha=0.5,
            )

        output_path = f'{IMAGE_DIR}/{n:03d}.png'
        plt.savefig(output_path)
        plt.close('all')
        n += 1
        print(f"Saved image: {output_path}")


main()
