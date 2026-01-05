#!/usr/bin/env python3

import numpy as np
import pandas as pd
import tensorflow as tf
import matplotlib.pyplot as plt

from numpy import pi, sin, cos, exp

from tensorflow.keras.layers import Input, Dense, Concatenate
from tensorflow.keras.models import Model
from tensorflow.keras import backend as K

def ground_truth(x):
    # Example of a ground truth amenable to a "partial loss function."
    return 10 * exp(-(x**2)/5000) * cos(0.05*pi*x) + 0.01*x

#def partial_loss_wrapper(input_layer):

def partial_loss(z_true, z_pred):
    x_pred = z_pred[:, 0]
    y_pred = z_pred[:, 1]
    x_true = z_true[:, 0]
    y_true = z_true[:, 1]

    #more_than_a = tf.less(a, x_true)
    #less_than_b = tf.less(x_true, b)
    more_than_a = tf.less(-10.0, x_true)
    less_than_b = tf.less(x_true, +10.0)

    loss_value = tf.cond(
        tf.logical_and(more_than_a, less_than_b),
        lambda: tf.keras.losses.mse(y_true, y_true),
        lambda: tf.keras.losses.mse(y_true, y_pred),
    )
    #partial_loss_model = (b - a)**2

    #breakpoint()

    #return partial_loss_data + partial_loss_model
    return loss_value


def partial_loss(z_true, z_pred):

    y_pred = z_pred[:, 1]
    y_true = z_true[:, 1]

    #losses = tf.cond(
    #    tf.less(y_pred, y_true),
    #    lambda: K.mean(y_pred),
    #    lambda: K.mean(y_pred),
    #)

    #print(losses.shape)

    #__import__('IPython').embed()

    return K.sum(K.square(y_true - y_pred))

def partial_loss_getting_closer():

    # THIS fucking works. Nothing else does.
    tf.map_fn(lambda o: tf.cond(o < 5, f1, f2), x)

    # Now this
    a = tf.constant(-5)
    b = tf.constant(+5)
    x = tf.range(-10, 11)
    y = tf.square(x)
    z = tf.stack([x, y], axis = 1)
    def f1(): return tf.constant(0)
    def f2(): return tf.constant(1)
    mask = tf.map_fn(lambda o: tf.cond(a < o < b, f1, f2), x)
    w = tf.stack([z[:, 0], z[:, 1] * mask], axis = 1)
    
### TODO: Remind yourself that tf.where is actually what you want
### whenever you feel like you want tf.cond

x_min = -1000.0
x_max = +1000.0
num_points = 10000
xs = np.linspace(x_min, x_max, num_points).reshape((-1, 1))
ys = ground_truth(xs).reshape((-1, 1))
zs = np.concatenate((xs, ys), axis = 1)
#xs = xs.ravel()
#ys = ys.ravel()

#breakpoint()

a = tf.Variable(-10.0, name = 'a')
b = tf.Variable(+10.0, name = 'b')

input_layer  = tf.keras.layers.Input(shape = (1,))

hidden_layer = tf.keras.layers.Dense(
    32,
    activation = 'relu'
)(input_layer)

predictions = tf.keras.layers.Dense(1)(hidden_layer)

skip_connection = input_layer
output_layer = tf.keras.layers.Concatenate()([skip_connection, predictions])

model = Model(inputs = input_layer, outputs = output_layer)

model.compile(
    loss = partial_loss,
    optimizer = 'adam',
)

#breakpoint()

model.fit(xs, zs)

plt.plot(xs, ys)
plt.show()

#breakpoint()
