#!/usr/bin/env python3

"""

Improving deep learning by treating neurons like neurons.

"""

import os
import sys
import numpy as np
import seaborn as sns
import tensorflow as tf
import matplotlib.cm as cm
import matplotlib.pyplot as plt

from collections import deque

from tensorflow.keras.layers import Input
from tensorflow.keras.layers import Dense
from tensorflow.keras.layers import Layer
from tensorflow.keras.layers import Dropout
from tensorflow.keras.models import Model
from tensorflow.keras.constraints import Constraint

from tensorflow.keras.layers import ReLU
from tensorflow.keras.layers import Activation

sns.set()

class RangeConstraint(Constraint):
    def __init__(self, min_value, max_value):
        self.min_value = min_value
        self.max_value = max_value
    def __call__(self, v):
        return tf.clip_by_value(v, self.min_value, self.max_value)

class ReaLU(Layer):

    def __init__(self,
                 initial_alpha = 0.0,
                 min_alpha = -1.0,
                 max_alpha = +1.0,
                 individually_trainable = True):

        self.initial_alpha = initial_alpha
        self.individually_trainable = individually_trainable
        self.min_alpha = min_alpha
        self.max_alpha = max_alpha
        super().__init__()


    def build(self, input_shape, *args, **kwargs):

        initializer = tf.keras.initializers.Constant(self.initial_alpha)

        self.alphas = self.add_weight(
            'alphas',
            shape = input_shape[1:],
            initializer = initializer,
            trainable = self.individually_trainable,
            constraint = RangeConstraint(self.min_alpha, self.max_alpha),
        )

        super().build(input_shape, *args, **kwargs)


    def call(self, x):
        return tf.where(x < 0, self.alphas*x, x)

    def compute_output_shape(self, input_shape):
        return input_shape


#preactivations = tf.constant([1.0, 2.0, 3.0, -1.0, -2.0, -3.0])
#activations1 = ReLU()(preactivations)
#activations2 = ReaLU()(preactivations)


def ground_truth(x):
    return 20*np.cos(2*np.pi*x/30) + 10*np.sin(2*np.pi*x/60) + (0.04)*x**2 - 30


def initializer(shape, name=None, dtype=None):
    xs = np.linspace(-0.2, +0.2, np.multiply(*shape)).reshape(shape)
    if xs.shape[0] == xs.shape[1]:
        xs = xs.T + xs
    return tf.keras.backend.variable(xs, name=name)


x_min = -50
x_max = +50
num_datapoints = 1000
xs_train = np.random.uniform(low = x_min, high = x_max, size = num_datapoints)

# third, try with multiplicative noise
mul_noise = np.random.normal(loc = 1, scale = 0.10, size = len(xs_train))
add_noise = np.random.normal(loc = 0, scale = 3.00, size = len(xs_train))
ys_train = mul_noise * ground_truth(xs_train) + add_noise

kwargs = {'use_bias': True}

input_layer = Input(shape = (1,))
hidden_layer = input_layer

num_layers = 8
nodes_per_layer = 2

mode = sys.argv[1] if len(sys.argv) > 1 else 'relu'
realus = []

for n in range(num_layers):
    hidden_layer = Dense(
        nodes_per_layer,
        activation = None,
        #kernel_initializer = initializer,
        **kwargs,
    )(hidden_layer)
    if mode == 'relu':
        realu = ReaLU(individually_trainable = False) # this is plain (possibly leaky) relu.
    elif mode == 'realu':
        realu = ReaLU(individually_trainable = True)
    elif mode == 'relu_plain':
        realu = ReLU()
    else:
        raise ValueError(f"Unrecognized mode.")

    realus.append(realu)
    hidden_layer = realu(hidden_layer)

optimizer = tf.keras.optimizers.Adam()

output_layer = Dense(1, activation = None, **kwargs)(hidden_layer)
model = Model(inputs = input_layer, outputs = output_layer)
model.compile(optimizer = optimizer, loss = 'mse', metrics = ['mse'])

dx = (x_max - x_min) / 1000
xs_test = np.arange(x_min, x_max, dx)
ys_test = ground_truth(xs_test)

epoch = 0

DATA_DIR = f'tf2-{mode}'
os.makedirs(DATA_DIR, exist_ok = True)

history_len = 10
history = deque([], maxlen = history_len)

epochs = 200

while epoch < epochs:

    fig, axes = plt.subplots(nrows = 1 + num_layers)
    fig.set_figheight(2*fig.get_figheight())
    prediction_axes = axes[0]
    weight_axes = axes[1:]

    model.fit(xs_train, ys_train, batch_size = 100, epochs = 1)

    ys_pred = model.predict(xs_test)

    if epoch % 10:
        history.appendleft(ys_pred)

    prediction_axes.set_ylim(-75, +75)
    prediction_axes.plot(xs_train, ys_train, 'o', alpha = 0.2, c = 'g')
    prediction_axes.plot(xs_test, ys_test, alpha = 0.5, c = 'b')

    for n, ys_pred_example in enumerate(history):
        alpha = 1 - (1/history_len)*n
        prediction_axes.plot(xs_test, ys_pred_example, alpha = alpha, c = 'r')

    for layer_num in range(num_layers):
        w, b = model.layers[1+2*layer_num].weights
        ax = weight_axes[layer_num]
        ax.grid(False)
        ax.imshow(w.numpy(), cmap = cm.RdBu, interpolation = 'bilinear')

    filename = f"{DATA_DIR}/{epoch:05d}.png"
    plt.savefig(filename)
    plt.close('all')
    print(f"Wrote {filename}")

    epoch += 1

    #try:
    #    for realu in realus:
    #        print(realu.alphas)
    #except:
    #    pass

# Make a video!
# ffmpeg -f image2 -r 24 -i tf2/%05d.png -vcodec libx264 -y network-training.mp4

