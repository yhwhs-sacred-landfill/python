#!/usr/bin/env python3

"""

Instructive Example of How Neural Networks Train

"""

import os
import sys
import numpy as np
import seaborn as sns
import tensorflow as tf
import matplotlib.cm as cm
import matplotlib.pyplot as plt

from collections import deque

from tensorflow.keras import backend as K
from tensorflow.keras.layers import Input
from tensorflow.keras.layers import Dense
from tensorflow.keras.layers import Dropout
from tensorflow.keras.models import Model
from tensorflow.keras.callbacks import ModelCheckpoint
from tensorflow.keras.callbacks import ReduceLROnPlateau
from tensorflow.keras.callbacks import LearningRateScheduler

sns.set()


def lr_schedule(epoch):
    """
        Learning Rate Schedule.

        Called automatically every epoch as part of callbacks during training.
    """
    lr_max = 0.01
    lr_min = 1e-4
    lr = max(lr_min, lr_max*((1 - 0.01)**epoch))
    return lr


def ground_truth(x):
    return 20*np.cos(2*np.pi*x/30) + 10*np.sin(2*np.pi*x/60) + (0.04)*x**2 - 30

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
mul_noise = np.random.normal(loc = 1, scale = 0.02, size = len(xs_train))
add_noise = np.random.normal(loc = 0, scale = 0.10, size = len(xs_train))
ys_train = mul_noise * ground_truth(xs_train) + add_noise


lr_scheduler = LearningRateScheduler(lr_schedule)
lr_reducer = ReduceLROnPlateau(
    monitor = 'loss',
    factor = np.sqrt(0.1),
    cooldown = 0,
    patience = 5,
    min_lr = 1e-7
)

callbacks = [lr_reducer, lr_scheduler]
callbacks = []

def coin(p = 0.5):
    return np.random.binomial(n = 1, p = p)

def leaky_relu(x):
    return tf.keras.activations.relu(x, alpha = 0.2)

def drop_activation(x, drop_prob = 0.5):
    if coin(p = drop_prob):
        return x
    else:
        return tf.keras.activations.relu(x)


def make_drop_activation_fn(drop_prob = 0.0, alpha = 0.0):

    def drop_activation(x, drop_prob = drop_prob):
        if coin(p = drop_prob):
            return x
        else:
            return tf.keras.activations.relu(x, alpha = alpha)
    return drop_activation


input_layer = Input(shape = (1,))
hidden_layer = input_layer

if True:

    num_layers = 30
    nodes_per_layer = 16

    for n in range(num_layers):

        layer_drop_prob = np.random.uniform(0.0, 1.0)
        leaky_relu_alpha = np.random.uniform(0.0, 1.0)
        #layer_drop_prob = 0.0
        #leaky_relu_alpha = 0.0

        layer_activation = make_drop_activation_fn(
            drop_prob = layer_drop_prob,
            alpha = leaky_relu_alpha,
        )

        hidden_layer = Dense(
            nodes_per_layer,
            activation = layer_activation,
        )(hidden_layer)

        #hidden_layer = tf.keras.layers.Dropout(0.1)(hidden_layer)

        print(f"Added layer {n:03d}")


optimizer = tf.keras.optimizers.Adam()
#optimizer = tf.keras.optimizers.Adam(learning_rate = lr_schedule(0))
#optimizer = tf.keras.optimizers.SGD(learning_rate = lr_schedule(0), momentum = 0.9)

output_layer = Dense(1, activation = None)(hidden_layer)

print(f"Compiling model.")

model = Model(inputs = input_layer, outputs = output_layer)
model.compile(optimizer = optimizer, loss = 'mse', metrics = ['mse'])

print(f"Model compiled.")

dx = (x_max - x_min) / 1000
xs_test = np.arange(x_min, x_max, dx)
ys_test = ground_truth(xs_test)

epoch = 0

DATA_DIR = f'network' if len(sys.argv) == 1 else sys.argv[1]
PLOT_DIR = f"{DATA_DIR}/plots"
SAVE_DIR = f'{DATA_DIR}/checkpoints'
CHECKPOINT_EVERY = 100

os.makedirs(PLOT_DIR, exist_ok = True)
os.makedirs(SAVE_DIR, exist_ok = True)

history_len = 10
history = deque([], maxlen = history_len)


fig, ax = plt.subplots(nrows = 1)
fig.set_figwidth(2*fig.get_figwidth())
prediction_axes = ax

while True:

    #model.fit(xs_train, ys_train, epochs = 1, batch_size = len(xs_train), callbacks = callbacks)
    model.fit(xs_train, ys_train, epochs = 1, batch_size = 100, callbacks = callbacks)

    ys_pred = model.predict(xs_test)

    if epoch % 10:
        history.appendleft(ys_pred)

    prediction_axes.set_ylim(-75, +75)
    prediction_axes.plot(xs_train, ys_train, 'o', alpha = 0.2, c = 'g')
    prediction_axes.plot(xs_test, ys_test, alpha = 0.5, c = 'b')

    for n, ys_pred_example in enumerate(history):
        alpha = 1 - (1/history_len)*n
        prediction_axes.plot(xs_test, ys_pred_example, alpha = alpha, c = 'r')

    filename = f"{PLOT_DIR}/{epoch:05d}.png"
    plt.savefig(filename)
    #plt.clf()
    plt.cla()
    #del fig, ax
    #plt.close('all')
    print(f"Wrote {filename}")

    if epoch and (epoch % CHECKPOINT_EVERY == 0):
        save_path = f"{SAVE_DIR}/saved-model-epoch-{epoch:05d}.h5"
        model.save(save_path)

    epoch += 1

# Make a video!
# ffmpeg -f image2 -r 24 -i tf2/%05d.png -vcodec libx264 -y network-training.mp4

