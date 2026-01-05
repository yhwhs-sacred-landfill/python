#!/usr/bin/env python3

import numpy as np
import tensorflow as tf
from tensorflow.keras import backend as K
from tensorflow.keras.models import Model, Sequential
from tensorflow.keras.layers import Layer, Input, Dense
from tensorflow.keras.layers import TimeDistributed
from tensorflow.keras.layers import RepeatVector

from tensorflow.python.keras import engine as KE


def run_asserts(model):

    W, b = model.weights
    assert model.output_shape == (None, 10, 8)
    assert model.input_shape == (None, 10, 16)
    assert W.shape == (16, 8) # W maps 8-D to 16-D, so they must transposing.
    assert b.shape == (8,)
    assert model.count_params() == 16*8 + 1*8 # kernel_weights + bias_weights

    [layer] = [l for l in model.layers if not isinstance(l, KE.InputLayer)]
    assert layer.input_shape == (None, 10, 16)
    assert layer.output_shape == (None, 10, 8)
    assert layer.count_params() == 16*8 + 1*8 # kernel_weights + bias_weights


layer = TimeDistributed(Dense(8), input_shape = (10, 16))
model = Sequential()
model.add(layer)
run_asserts(model)

input_layer = Input(shape = (10, 16))
output_layer = TimeDistributed(Dense(8))(input_layer)
model = Model(inputs = input_layer, outputs = output_layer)
run_asserts(model)

# Tl;dr: So TimeDistributed is literally just applying *one* dense network
# with shared weights across every 'time step' of a tensor. The conventional
# ordering of the axes is (batch_size, num_timesteps, num_features)

