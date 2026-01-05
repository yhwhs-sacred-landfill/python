#!/usr/bin/env python3

"""

Unlike traditional computing, software 2.0 does not involve
telling machines what to do, but rather telling machines how to learn.

The core of this approach is differentiable computation, and therefore the right place to start is not with neural networks or prediction,
but in learning to compute with loss functions.

"""

import os
import sys
import numpy as np
import pandas as pd
import seaborn as sns
import tensorflow as tf
import multiprocessing as mp
import matplotlib.pyplot as plt

from tensorflow.keras import backend as K
from tensorflow.keras.models import Model
from tensorflow.keras.optimizers import SGD, RMSprop, Adam
from tensorflow.keras.layers import Dense, Layer, Input
from tensorflow.keras.losses import binary_crossentropy
from tensorflow.keras.losses import mae, mse, cosine_similarity
from tensorflow.keras.losses import sparse_categorical_crossentropy
from tensorflow.keras.activations import elu, relu, softmax, sigmoid, tanh
from tensorflow.keras import activations, layers, models, optimizers

sns.set()

a = tf.Variable(-10.0, name = 'a')
b = tf.Variable(+10.0, name = 'b')

vars = [a, b]

n = 0

dest_init = 0.0
dest = dest_init

xmin, xmax = (-10, +10)
ymin, ymax = (-50, +50)

optimizer_name = sys.argv[1] # 'manual'

MAX_EPOCHS = 1337
SHOW_TARGET = False
target_vis = 'target_' + ('visible' if SHOW_TARGET else 'invisible')
DATA_DIR = f'moving_target_optimizer_{optimizer_name}_{target_vis}'

# optimizer
lr = 0.01
if optimizer_name == 'manual':
    optimizer = None
elif optimizer_name == 'sgd':
    optimizer = SGD(learning_rate = lr)
elif optimizer_name == 'sgd_momentum_0.9':
    optimizer = SGD(learning_rate = lr, momentum = 0.9)
elif optimizer_name == 'sgd_momentum_0.99':
    optimizer = SGD(learning_rate = lr, momentum = 0.99)
elif optimizer_name == 'rmsprop_lr_10x':
    optimizer = RMSprop(learning_rate = 10*lr)
elif optimizer_name == 'adam':
    optimizer = Adam(learning_rate = lr)
elif optimizer_name == 'adam_lr_10x':
    optimizer = Adam(learning_rate = 10*lr)
elif optimizer_name == 'adam_lr_100x':
    optimizer = Adam(learning_rate = 100*lr)
else:
    raise ValueError(f"Unrecognized optimizer: {optimizer_name}")

os.makedirs(DATA_DIR, exist_ok = True)


while True:

    with tf.GradientTape(persistent = True) as g:
        g.watch(vars)
        # the variable 'a' leads in the dynamic loss function.
        loss = tf.square(a - b) + tf.square(a - dest)

    vars_and_grads = {var : g.gradient(loss, var) for var in vars}
    grads_and_vars = {grad : var for var, grad in vars_and_grads.items()}

    lines = []

    for var, grad in vars_and_grads.items():

        name = var.name.split(':')[0]

        s = f"{name}: value {var.numpy():.02f}, grad {grad.numpy():.02f}"

        lines.append(s)

        plt.plot(
            var.numpy(),
            grad.numpy(),
            'o',
            color = 'g' if name == 'a' else 'r',
            alpha = 0.75,
            label = name,
        )

    if SHOW_TARGET:
        plt.plot(
            dest,
            0,
            'o',
            color = 'k',
            alpha = 0.5,
            label = 'target',
        )

    # backpropagation
    if optimizer_name == 'manual':

        # backprop manually
        for var, grad in vars_and_grads.items():
            var.assign(var - lr*grad)

    else:
        # backprop with an optimizer
        optimizer.apply_gradients(grads_and_vars.items())

    message = ' | '.join(lines)
    print(f"Epoch {n:05d}: {message}")

    plt.title(
        f"Optimizer: {optimizer_name} (Epoch {n:05d})\n"
        r"Loss: $(a - b)^2 + (a - target)^2$"
    )
    plt.xlim(xmin, xmax)
    plt.ylim(ymin, ymax)
    plt.xlabel("Variable values")
    plt.ylabel("Variable gradients")
    plt.legend(loc = 'upper left')
    plt.savefig(f"{DATA_DIR}/{n:05d}.png")

    plt.clf()

    n += 1

    # dynamically update the target point toward which 'a' is aiming.
    dest = dest_init + 5*np.sin(2 * np.pi * (n / 200.0))

    if n >= MAX_EPOCHS: break

# make a video
os.system(
    f"ffmpeg -f image2 -r 24 -i {DATA_DIR}/%05d.png "
    f"-vcodec libx264 -y {DATA_DIR}.mp4"
)

