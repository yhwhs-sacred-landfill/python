#!/usr/bin/python3

import os
import sys
import numpy as np
import multiprocessing as mp
import matplotlib.pyplot as plt

import tensorflow as tf

from tensorflow.keras import backend as K
from tensorflow.keras.models import Model
from tensorflow.keras.layers import Layer, Input, Dense

# Tensorflow probability works now!
import tensorflow_probability as tfp
Distribution = tfp.distributions.Normal

optimizer = tf.keras.optimizers.SGD(momentum = 0.01)

initial_mean = tf.Variable(5.0)
initial_std  = tf.Variable(7.0)
distribution = Distribution(loc = initial_mean, scale = initial_std)

target_mean = -32.0
target_std = 2.0
target_distribution = Distribution(target_mean, target_std)

batch_num = 0

num_samples_per_batch = 1000

while True:

    with tf.GradientTape() as tape:

        variables = distribution.variables

        tape.watch(variables)

        samples = distribution.sample(sample_shape = (num_samples_per_batch,))

        # statistics
        sample_mean = tf.reduce_mean(samples)
        sample_std = tf.sqrt(tf.reduce_mean((samples - sample_mean)**2))

        # loss
        kl_divergence  = distribution.kl_divergence(target_distribution)
        kl_divergence += target_distribution.kl_divergence(distribution)
        loss = kl_divergence

        gradients = tape.gradient(loss, variables)
        grads_and_vars = list(zip(gradients, variables))
        optimizer.apply_gradients(grads_and_vars)

        current_mean = distribution.loc.numpy()
        current_std  = distribution.scale.numpy()

        print(
            f"{batch_num:05d}: "
            f"current mean = {current_mean:.04f}, "
            f"current_std = {current_std:.04f}, "
            f"kl_divergence = {kl_divergence:.04f}"
        )

    batch_num += 1

    os.makedirs('plots', exist_ok = True)
    if True:
        xs = np.linspace(-40, +40, 1000)
        target_ys = target_distribution.prob(xs)
        current_ys = distribution.prob(xs)
        plt.xlim((xs[0], xs[-1]))
        plt.ylim((0.0, 0.2))
        target_color = 'g'
        current_color = 'b'
        plt.plot(xs, target_ys, c = target_color, label = 'target')
        plt.plot(xs, current_ys, c = current_color, label = 'current')
        plt.fill_between(xs, 0.0*target_ys, target_ys, color = target_color, alpha = 0.5)
        plt.fill_between(xs, 0.0*current_ys, current_ys, color = current_color, alpha = 0.5)
        plt.legend()
        plt.savefig(f"plots/{batch_num:05d}.png")
        plt.close('all')
        #plt.hist(samples, bins = 20)

