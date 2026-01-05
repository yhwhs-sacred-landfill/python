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


values = [3, 1, 4, 1, 5, 9, 2, 6]
rt1 = tf.RaggedTensor.from_row_splits(values, row_splits=[0, 4, 4, 7, 8, 8])
rt2 = tf.RaggedTensor.from_row_lengths(values, row_lengths=[4, 0, 3, 1, 0])
rt3 = tf.RaggedTensor.from_row_starts(values, row_starts=[0, 4, 4, 7, 8])
rt4 = tf.RaggedTensor.from_row_limits(values, row_limits=[4, 4, 7, 8, 8])
rt5 = tf.RaggedTensor.from_value_rowids(
    values, value_rowids=[0, 0, 0, 0, 2, 2, 2, 3], nrows=5)

assert [*rt1.shape] == [5, None]

values = [[3, 1, 4, 1], [], [5, 9, 2], [6], []]
lengths = list(map(len, values))
raveled = reduce(lambda a, b: a + b, values)
rt = tf.RaggedTensor.from_row_lengths(raveled, row_lengths = lengths)
ragged_sum = tf.reduce_sum(rt, axis = 1)
ragged_max = tf.reduce_max(rt, axis = 1)  # empty gets -2147483648 == 2**32/2
ragged_avg = tf.reduce_mean(rt, axis = 1) # empty gets nan

