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
Normal = tfp.distributions.Normal

optimizer = tf.keras.optimizers.SGD()

m = tf.Variable(5.0)
s = tf.Variable(7.0)
normal = Normal(loc = m, scale = s)

target_mean = -32.0
target_std = 2.0

while True:

    with tf.GradientTape() as tape:

        variables = normal.variables

        tape.watch(variables)

        samples = normal.sample(sample_shape = (100,))

        # statistics
        sample_mean = tf.reduce_mean(samples)
        sample_std = tf.sqrt(tf.reduce_mean((samples - sample_mean)**2))

        # loss
        kl_divergence = normal.kl_divergence(Normal(target_mean, target_std))
        loss = kl_divergence

        gradients = tape.gradient(loss, variables)
        grads_and_vars = list(zip(gradients, variables))
        optimizer.apply_gradients(grads_and_vars)

        current_mean = normal.loc.numpy()
        current_std  = normal.scale.numpy()
        #print(f"distribution: m = {current_mean}, s = {current_std}, "
        #      f"sample: m = {sample_mean}, s = {sample_std}")

        print(f"current mean = {current_mean:.04f}, current_std = {current_std:.04f}, kl_divergence = {kl_divergence:.04f}")
