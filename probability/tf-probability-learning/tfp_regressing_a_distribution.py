#!/usr/bin/env python3

import os
import sys
import numpy as np
import matplotlib.pyplot as plt

import tensorflow as tf
from tensorflow.keras import models
from tensorflow.keras import layers
from tensorflow.keras import optimizers

import tensorflow_probability as tfp
tfd = tfp.distributions

tf.keras.backend.set_floatx('float64')

def get_data(x_min=-10.0, x_max=+10.0, num_points=1000):
    xs = np.linspace(x_min, x_max, num_points)
    ys = 0.05*(xs**2)
    es = np.random.normal(loc=0.0, scale=5.0*np.sin(0.6*xs)**2)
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


def regress_distribution():

    import tensorflow as tf
    import tensorflow_probability as tfp
    tfd = tfp.distributions

    # Build model.
    model = tf.keras.Sequential([
      tf.keras.layers.Dense(20, activation='relu'),
      tf.keras.layers.Dense(20, activation='relu'),
      tf.keras.layers.Dense(20, activation='relu'),
      tf.keras.layers.Dense(1+1),
      tfp.layers.DistributionLambda(lambda t:
            tfd.Normal(loc=t[..., :1], scale=tf.nn.softplus(t[..., 1:]))
        ),
    ])

    xs, ys = get_data()
    (x_train, y_train), (x_test, y_test) = train_test_split(xs, ys)

    negloglik = lambda y, p_y: -p_y.log_prob(y)

    # Do inference.
    model.compile(
        optimizer=optimizers.Adam(learning_rate=0.002),
        loss=negloglik
    )

    model.fit(x_train, y_train, epochs=500, verbose=True)

    # Make predictions.
    xs = np.concatenate([x_train, x_test])
    xs.sort()
    y_pred = model(xs.reshape(-1, 1))

    mean = y_pred.mean()
    stddev = y_pred.stddev()
    mean_plus_2_stddev = mean - 2. * stddev
    mean_minus_2_stddev = mean + 2. * stddev

    fig, axes = plt.subplots(nrows=2)

    ys_lower = tf.squeeze(mean_minus_2_stddev)
    ys_upper = tf.squeeze(mean_plus_2_stddev)

    axes[0].plot(xs, mean, color='r')

    axes[0].fill_between(
        xs,
        ys_lower,
        ys_upper,
        color='g',
        alpha=0.3,
    )

    y_pred_test = model(x_test.reshape(-1, 1))

    axes[0].scatter(x_train, y_train, label = 'train data', alpha=0.7)

    # To compare to test data:
    #axes[0].scatter(x_test, y_test, label = 'test data', alpha=0.7)

    # To sample from your network's output (!!) since it's a distribution ;)
    #axes[0].scatter(x_test, y_pred_test.sample().numpy().ravel(), label = 'sample pred', alpha=0.7)

    y_dist = model(xs.reshape(-1, 1))
    uniform_entropy = -np.log(1/(np.max(ys)-np.min(ys)))
    y_pred_entropy = y_dist.entropy().numpy().ravel()
    y_pred_compression = uniform_entropy - y_pred_entropy
    axes[1].plot(xs, y_pred_compression, alpha=0.7)

    axes[0].set_title('Regressing a distribution.')
    axes[1].set_title('Compression in bits relative to null model.')

    plt.legend()
    plt.show()


regress_distribution()
