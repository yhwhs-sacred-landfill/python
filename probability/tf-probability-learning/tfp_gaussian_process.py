#!/usr/bin/python3

import numpy as np
import tensorflow as tf
import tensorflow_probability as tfp

tfd = tfp.distributions
psd_kernels = tfp.math.psd_kernels

# Now let's try this ourselves.
def get_data(x_min=-10.0, x_max=+10.0, num_points=1000):
    xs = np.linspace(x_min, x_max, num_points)
    ys = xs*(0.5 + np.sin(2*np.pi*xs))
    es = np.random.normal(loc=0.0, scale=0.5*np.abs(ys))
    Ys = ys + es
    return (xs, Ys)

def train_test_split(xs, ys, train_frac=0.9):
    # make train and test sets
    indices = np.random.permutation(np.arange(len(xs)))
    N = len(indices)
    I = int(N*train_frac)
    train_indices = indices[:I]
    test_indices = indices[I:]
    x_train, y_train = xs[train_indices], ys[train_indices]
    x_test, y_test = xs[test_indices], ys[test_indices]
    return (x_train, y_train), (x_test, y_test)

xs, ys = get_data()

num_points = len(xs)
# Index points should be a collection of feature vectors. In this
# example, we're using 1-d vectors, so we just need to reshape the output from
# np.linspace, to give a shape of (100, 1).
index_points = np.expand_dims(np.linspace(-1., 1., num_points), -1)
index_points = np.stack([xs,ys], axis=1)

# Define a kernel with default parameters.
kernel = psd_kernels.ExponentiatedQuadratic(feature_ndims=1)

gp = tfd.GaussianProcess(kernel, index_points)

samples = gp.sample(10)
# ==> 10 independently drawn, joint samples at `index_points`

noisy_gp = tfd.GaussianProcess(
    kernel=kernel,
    index_points=index_points,
    observation_noise_variance=.05
)

noisy_samples = noisy_gp.sample(10)
# ==> 10 independently drawn, noisy joint samples at `index_points`

plt.scatter(xs, samples[0])

