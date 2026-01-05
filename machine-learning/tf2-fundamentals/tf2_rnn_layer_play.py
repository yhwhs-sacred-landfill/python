#!/usr/bin/env python3

import os
import sys
import numpy as np
import pandas as pd
import multiprocessing as mp
import matplotlib.pyplot as plt

import tensorflow as tf
from tensorflow.keras import backend as K
from tensorflow.keras import layers as KL
from tensorflow.keras import models as KM
from tensorflow.keras import losses as KLO
from tensorflow.keras import optimizers as KO
from tensorflow.keras import activations as KA
from tensorflow.keras.models import Model, Sequential
from tensorflow.keras.layers import Layer, Input, Dense, Flatten

a = tf.random.normal((10, 10, 10, 10))
flattened = tf.keras.layers.Flatten()(a)
assert flattened.shape == (10, 1000)

# gru
b = tf.random.normal((10, 20, 30))
gru = tf.keras.layers.GRU(40)
o = gru(b)
assert o.shape == (10, 40)

# grucell + rnn
c = tf.random.normal((10, 20, 30))
gru = tf.keras.layers.GRUCell(40)
rnn = tf.keras.layers.RNN(gru)
o = rnn(c)
assert o.shape == (10, 40)

# [grucells] + rnn
d = tf.random.normal((10, 20, 30))
grus = [tf.keras.layers.GRUCell(40) for _ in range(3)]
rnn = tf.keras.layers.RNN(grus)
o = rnn(d)
assert o.shape == (10, 40)

# [lstmcells] + rnn
e = tf.random.normal((10, 20, 30))
grus = [tf.keras.layers.LSTMCell(40) for _ in range(3)]
rnn = tf.keras.layers.RNN(grus)
o = rnn(e)
assert o.shape == (10, 40)

