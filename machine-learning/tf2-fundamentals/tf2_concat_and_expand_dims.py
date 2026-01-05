#!/usr/bin/env python3

import numpy as np
import pandas as pd
import tensorflow as tf
import multiprocessing as mp
import matplotlib.pyplot as plt

from tensorflow.keras import backend as K
from tensorflow.keras.models import Model
from tensorflow.keras.optimizers import Adam, SGD
from tensorflow.keras.layers import Dense, Layer, Input
from tensorflow.keras.losses import binary_crossentropy
from tensorflow.keras.losses import mae, mse, cosine_similarity
from tensorflow.keras.losses import sparse_categorical_crossentropy
from tensorflow.keras.activations import elu, relu, softmax, sigmoid, tanh
from tensorflow.keras import activations, layers, models, optimizers

# concat
a = tf.constant(1.0, shape = (5,))
b = tf.constant(2.0, shape = (1,5))
c = tf.constant(3.0, shape = (5,1))

tf.concat([a, b], axis = 1) # fails
tf.concat([b, c], axis = 1) # fails
tf.concat([a, c], axis = 1) # fails

a_re = tf.reshape(a, shape = (-1, 1))
b_re = tf.reshape(b, shape = (-1, 1))
c_re = tf.reshape(c, shape = (-1, 1))

tf.concat([a_re, b_re], axis = 1) # works
tf.concat([b_re, c_re], axis = 1) # works
tf.concat([a_re, c_re], axis = 1) # works

ravel = lambda tensor: tf.reshape(tensor, shape = (-1, 1))
tf.concat([ravel(a), ravel(b)], axis = 1) # works

tf.transpose(c, perm = [0, 1]).shape
tf.transpose(c, perm = [1, 0]).shape

# expand_dims
t = tf.reshape(tf.range(2*3*5), [2,3,5])
tf.shape(tf.expand_dims(t, 0))  # [1, 2, 3, 5]
tf.shape(tf.expand_dims(t, 2))  # [2, 3, 1, 5]
tf.shape(tf.expand_dims(t, 3))  # [2, 3, 5, 1]

# weird thing: tf.shape(t) returns a Tensor, t.shape returns a TensorShape

