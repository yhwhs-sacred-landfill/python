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
from tensorflow.keras.layers import Layer, Input, Dense


def test_tf2_hashtable():

    table = tf.lookup.experimental.DenseHashTable(
        key_dtype = tf.int32,
        value_dtype = tf.int32,
        default_value = -1,
        empty_key = 0,
        deleted_key = -1,
    )

    table.insert([1,2,3], [9,8,7])

    tf.assert_equal(table.lookup(1), 9)
    tf.assert_equal(table.lookup([1,2]), [9,8])
    tf.assert_equal(table.lookup([3,4]), [7,-1])
