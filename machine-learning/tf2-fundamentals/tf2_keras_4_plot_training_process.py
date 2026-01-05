#!/usr/bin/env python3

"""

Instructive Examples of How Neural Networks Train:

1. Run this with nodes_per_layer = 16.

2. Run this with nodes_per_layer = 32.

"""

import os
import numba
import numpy as np
import seaborn as sns
import tensorflow as tf
import matplotlib.cm as cm
import matplotlib.pyplot as plt

from collections import deque

from tensorflow.keras.layers import Input
from tensorflow.keras.layers import Dense
from tensorflow.keras.layers import Dropout
from tensorflow.keras.models import Model

sns.set()


def leaky_relu(x):
    return tf.keras.activations.relu(x, alpha = 0.2)

@numba.vectorize
def ground_truth(x):
    return 20*np.cos(2*np.pi*x/30) + 10*np.sin(2*np.pi*x/60) + (0.04)*x**2 + 20

@numba.vectorize
def ground_truth_cubic(x):
    return 60*np.cos(2*np.pi*x/30) + 40*np.sin(2*np.pi*x/60) + (0.01)*x**2 + (0.0002)*x**3 + 20

x_min = -50
x_max = +50
num_datapoints = 1000
xs_train = np.random.uniform(low = x_min, high = x_max, size = num_datapoints)
#xs_train = np.array([x for x in xs_train if not -20 < x < +20] + [0])

# first, try with no noise
# ys_train = ground_truth(xs_train)

# second, try with additive noise
#noise = np.random.normal(loc = 0, scale = 1.00, size = len(xs_train))
#ys_train = noise + ground_truth(xs_train)

# third, try with multiplicative noise
mul_noise = np.random.normal(loc = 1, scale = 0.01, size = len(xs_train))
add_noise = np.random.normal(loc = 0, scale = 0.10, size = len(xs_train))
ys_train = mul_noise * ground_truth(xs_train) + add_noise


nodes_per_layer = 32

def initializer0(shape, name=None, dtype=None):
    xs = np.linspace(-1.0, 1.0, np.multiply(*shape)).reshape(shape)
    return tf.keras.backend.variable(xs, name=name)

def initializer(shape, name=None, dtype=None):
    xs = np.linspace(-1.0, 1.0, np.multiply(*shape)).reshape(shape)
    if xs.shape[0] == xs.shape[1]:
        xs = xs.T + xs
    return tf.keras.backend.variable(xs, name=name)

kwargs = {'use_bias': True}

input_layer = Input(shape = (1,), batch_size = 50)
hidden_layer = input_layer

num_layers = 4

for _ in range(num_layers):
    hidden_layer = Dense(
        nodes_per_layer,
        activation = leaky_relu,
        kernel_initializer = initializer,
    )(hidden_layer)
    hidden_layer = Dropout(0.1)(hidden_layer)

#sgd_optimizer = tf.keras.optimizers.SGD(momentum = 0.9)
adam_optimizer = tf.keras.optimizers.Adam(beta_2 = 0.98)

output_layer = Dense(1, activation = None, **kwargs)(hidden_layer)
model = Model(inputs = input_layer, outputs = output_layer)
model.compile(optimizer = adam_optimizer, loss = 'mse', metrics = ['mse'])

# test
dx = (x_max - x_min) / 1000
xs_test = np.arange(x_min, x_max, dx)
ys_test = ground_truth(xs_test)

epoch = 0

DATA_DIR = 'tf2'
os.makedirs(DATA_DIR, exist_ok = True)

history_len = 10
history = deque([], maxlen = history_len)


while True:

    #fig, axes = plt.subplots(nrows = 1 + 3)
    fig, axes = plt.subplots(nrows = 1 + num_layers)
    fig.set_figheight(2*fig.get_figheight())
    prediction_axes = axes[0]
    weight_axes = axes[1:]

    model.fit(xs_train, ys_train, epochs = 10)

    ys_pred = model.predict(xs_test)

    if epoch % 10:
        history.appendleft(ys_pred)

    #prediction_axes.set_ylim(-50, +110)
    prediction_axes.plot(xs_train, ys_train, 'o', alpha = 0.2, c = 'g')
    prediction_axes.plot(xs_test, ys_test, alpha = 0.5, c = 'b')

    for n, ys_pred_example in enumerate(history):
        alpha = 1 - (1/history_len)*n
        prediction_axes.plot(xs_test, ys_pred_example, alpha = alpha, c = 'r')

    #plt.title(f"Network training, epoch {epoch:05d}")

    for layer_num in range(num_layers):
        w, b = model.layers[1+2*layer_num].weights
        ax = weight_axes[layer_num]
        ax.grid(False)
        ax.imshow(w.numpy(), cmap = cm.RdBu)

    filename = f"{DATA_DIR}/{epoch:05d}.png"
    plt.savefig(filename)
    plt.clf()
    fig.clear()
    [ax.cla() for ax in axes]
    print(f"Wrote {filename}")

    #if epoch == 0:
    #    __import__('IPython').embed()

    epoch += 1
