#!/usr/bin/python3

import os
import sys
import glob
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

import tensorflow as tf
from tensorflow.keras import models
from tensorflow.keras import layers

import tensorflow_probability as tfp
tfd = tfp.distributions

tf.keras.backend.set_floatx('float64')

def example_1():

    xs = np.linspace(-10.0, +10.0, 1000)
    ys = xs*(0.5 + np.sin(2*np.pi*xs))
    es = np.random.normal(loc=0.0, scale=0.5*np.abs(ys))
    Ys = ys + es

    model = models.Sequential([
        layers.Dense(1),
        layers.Dense(3, activation='relu'),
        layers.Dense(1+1),
        tfp.layers.DistributionLambda(lambda t:
            tfd.Normal(loc=t[..., 0], scale=tf.nn.softplus(t[..., 1]))
        )
    ])

    model.compile(optimizer='adam', loss=lambda y, rv_y: -rv_y.log_prob(y))

    xs = xs.reshape(-1,1)
    Ys = Ys.reshape(-1,1)

    model.fit(xs, Ys)
    dist = model(xs)

    xs = xs.ravel()
    Ys = Ys.ravel()

    plt.scatter(xs, Ys, label = 'true data')
    plt.scatter(xs, dist.sample(), label = 'sample 1')
    plt.scatter(xs, dist.sample(), label = 'sample 2')
    plt.legend()
    plt.show()

example_1()
