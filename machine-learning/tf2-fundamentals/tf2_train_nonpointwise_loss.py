#!/usr/bin/env python3

import os
import sys
import time
import itertools
import numpy as np
import pandas as pd
import multiprocessing as mp
import matplotlib.pyplot as plt

import tensorflow as tf
from tensorflow.keras import backend as K
from tensorflow.keras import layers
from tensorflow.keras import models
from tensorflow.keras import losses
from tensorflow.keras import optimizers
from tensorflow.keras import activations
from tensorflow.keras.models import Model
from tensorflow.keras.layers import Input, Dense, Layer

def pointless_loss(critic, action):
    print(f"critic: {critic}")
    print(f"action: {action}")
    #action_v = action[0]
    #critic_v = critic[0]

    critic_mean = tf.reduce_mean(critic)
    action_mean = tf.reduce_mean(action)
    action_std  = tf.reduce_mean(tf.square(action - action_mean))
    critic_std  = tf.reduce_mean(tf.square(critic - critic_mean))

    loss = 0.0

    # minimize action std
    # loss += action_std

    # match critic's std
    loss += (critic_std - action_std)**2

    # try to make action's mean close to critic's mean
    loss += (critic_mean - action_mean)**2

    return loss


num_units = 10
num_features = 100
inputs = Input(shape = (num_features,))
hidden_layer = Dense(num_units, activation = activations.relu)(inputs)
#hidden_layer = Dense(num_units, activation = activations.relu)(hidden_layer)
hidden_layer = Dense(num_units, activation = activations.relu)(hidden_layer)
outputs = Dense(num_features, activation = None)(hidden_layer)
model = Model(inputs = inputs, outputs = outputs)

model.compile(
    optimizers.SGD(learning_rate = 1e-4),
    loss = pointless_loss,
)

# These all seem to be the same:
# ==============================
# model.predict(xs)
# model(xs)
# model.call(tf.constant(xs))

DATA_DIR = 'plots-training-with-pointless-loss'
os.makedirs(DATA_DIR, exist_ok = True)

for step in itertools.count():

    #critic = inputs
    #action = outputs

    xs = 10.0*np.ones(shape = (1, num_features)) + 2*np.sin(np.linspace(0, 2*np.pi, num_features))
    xs = tf.constant(xs.astype(np.float32))

    with tf.GradientTape() as tape:

        # tape.watch(model.trainable_weights)
        action = model(xs)
        critic = xs

        loss = model.loss(critic, action)

    grads = tape.gradient(loss, model.trainable_weights)
    model.optimizer.apply_gradients(zip(grads, model.trainable_weights))

    if step % 10 == 0:
        fig, axes = plt.subplots(nrows = 2)
        fig.set(figheight = 8, figwidth = 8, dpi = 150)

        ax0 = axes[0]
        ax1 = axes[1]

        xs = xs.numpy().ravel()
        x = np.arange(len(xs))
        a = action.numpy().ravel()
        c = critic.numpy().ravel()

        [line] = ax0.plot(x, a, 'o', alpha = 0.5, color = 'b')
        line.set_label('action')

        ax0.plot(x, c, 'o', alpha = 0.5, color = 'r', label = 'critic')
        ax0.set_ylim(-10.0, 20.0)

        # show all weights in a big crazy matrix
        weights = np.concatenate([tensor.numpy().ravel() for tensor in model.weights])
        num_weights = len(weights)
        width = height = next(itertools.dropwhile(lambda x: x**2 < num_weights, itertools.count()))
        weights = np.concatenate([weights, np.zeros(shape = (width*height - num_weights))])
        weights = weights.reshape((width, height))

        m = weights
        m1 = (m - m.min())
        m2 = m1/m1.max()
        m3 = m2*255
        plot_weights = m3.astype(int)
        ax1.imshow(plot_weights, interpolation = 'bilinear', cmap = plt.cm.RdBu, label = 'weights')

        ax0.legend(loc = 'upper right')
        plt.suptitle(f'Network training with "pointless" loss function: {step:05d}')
        plt.savefig(f"{DATA_DIR}/{step:05d}.png")
        plt.close('all')

        print(action)
        print(critic)
        print(model.trainable_weights)
        print(plot_weights)

    if step > 1000: break
