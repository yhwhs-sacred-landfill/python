#!/usr/bin/python3

import os
import sys
import numpy as np
import pandas as pd
import multiprocessing as mp
import matplotlib.pyplot as plt

import tensorflow as tf
import tensorflow_probability as tfp
from tensorflow_probability import distributions as tfd

def density_ratio_trick():

    xs = tf.linspace(-10.0, +10.0, 1000)
    dist1 = tfd.Normal(loc = +2.0, scale = 3.0)
    dist2 = tfd.Normal(loc = -2.0, scale = 3.0)
    ys1 = dist1.prob(xs)
    ys2 = dist2.prob(xs)
    density_ratio1 = ys1/ys2
    density_ratio2 = ys2/ys1

    fig, (ax1, ax2) = plt.subplots(nrows=2)
    ax1.plot(xs, ys1, label = 'dist1')
    ax1.plot(xs, ys2, label = 'dist2')

    ax2.plot(xs, density_ratio1, label = 'density_ratio1')
    ax2.plot(xs, density_ratio2, label = 'density_ratio2')
    plt.title(f"Density Ratio Trick")
    plt.legend()
    plt.show()


def density_ratio_trick_larry_summers_edition():

    xs = tf.linspace(-20.0, +20.0, 1000)
    dist1 = tfd.Normal(loc = 0.0, scale = 4.0)
    dist2 = tfd.Normal(loc = 0.0, scale = 5.0)
    ys1 = dist1.prob(xs)
    ys2 = dist2.prob(xs)
    density_ratio1 = ys1/ys2
    density_ratio2 = ys2/ys1

    fig, (ax1, ax2) = plt.subplots(nrows=2)
    plt.suptitle(f"Density Ratio Trick: Larry Summers Edition")

    ax1.plot(xs, ys1, label = 'dist1')
    ax1.plot(xs, ys2, label = 'dist2')

    ax2.plot(xs, density_ratio1, label = 'density_ratio1')
    ax2.plot(xs, density_ratio2, label = 'density_ratio2')
    plt.legend()
    plt.show()


density_ratio_trick()
density_ratio_trick_larry_summers_edition()

