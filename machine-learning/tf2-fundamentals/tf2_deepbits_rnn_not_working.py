#!/usr/bin/env python3

import math
import random
import numpy as np
import tensorflow as tf
import multiprocessing as mp
import matplotlib.pyplot as plt

from tensorflow.keras.models import Model
from tensorflow.keras.layers import RNN, LSTM, GRU
from tensorflow.keras.layers import Input, Dense, Reshape

def bytes_to_bitlist(bytes):
    bitstrings = [b[2:].zfill(8) for b in map(bin, bytes)]
    bitstrings = list(map(lambda it: it[::-1], bitstrings))
    bits = ''.join(bitstrings)
    bitlist = list(bits)
    return bitlist


def int_to_bitlist(n, num_bits = 64):
    num_bytes = math.ceil(num_bits / 8)
    bytes = n.to_bytes(num_bytes, 'little')
    bitlist = bytes_to_bitlist(bytes)
    return bitlist


def int_to_bytes(n, num_bits = 64):
    num_bytes = math.ceil(num_bits / 8)
    bytes = n.to_bytes(num_bytes, 'little')
    return bytes


def random_bytes(num_bits = 64):
    n = random.randint(0, 2**num_bits)
    num_bytes = math.ceil(num_bits / 8)
    bytes = n.to_bytes(num_bytes, 'little')
    return bytes


def ground_truth(n):
    return n+1


def get_feature_label_pair(n = None, num_bits = 64):

    if n is None:
        n = random.randint(0, 2**num_bits)
        num_bytes = math.ceil(num_bits / 8)
        input_bytes = n.to_bytes(num_bytes, 'little')
    else:
        input_bytes = int_to_bytes(n, num_bits = num_bits)

    input_bitlist = bytes_to_bitlist(input_bytes)

    label_value = ground_truth(n)
    label_bitlist = int_to_bitlist(label_value, num_bits = num_bits)
    # sanity check version:
    # return (input_bitlist, input_bitlist)
    # hard mode version:
    return (input_bitlist, label_bitlist)


def get_batch(batch_size = 100):

    features_list, labels_list = [], []

    for n in range(batch_size):
        features, labels = get_feature_label_pair()
        features_list.append(features)
        labels_list.append(labels)

    labels_batch   = tf.stack([list(map(int, xs)) for xs in labels_list])
    features_batch = tf.stack([list(map(int, xs)) for xs in features_list])
    features_batch = tf.expand_dims(features_batch, 2)

    return (features_batch, labels_batch)


def get_unit_batch(n):

    features_list, labels_list = [], []

    features, labels = get_feature_label_pair(n)
    features_list.append(features)
    labels_list.append(labels)

    labels_batch   = tf.stack([list(map(int, xs)) for xs in labels_list])
    features_batch = tf.stack([list(map(int, xs)) for xs in features_list])
    features_batch = tf.expand_dims(features_batch, 2)

    return (features_batch, labels_batch)


def generate_batches(batch_size):
    while True:
        features_batch, labels_batch = get_batch(batch_size = batch_size)
        yield (features_batch, labels_batch)

def build_model(batch_size = 10):

    features, labels = get_batch(batch_size = batch_size)
    input_shape = features.shape[1:]
    output_shape = labels.shape[1]
    hidden_shape = input_shape[1]

    leaky_relu = lambda x: tf.keras.activations.relu(x, alpha = 0.2)

    # gru:
    # input shape:  (batch_size, timesteps, features)
    # output_shape: (batch_size, num_units)
    input_layer = Input(shape = input_shape)
    hidden_layer = input_layer
    hidden_layer = GRU(32)(hidden_layer)
    hidden_layer = Reshape((32,1))(hidden_layer)
    hidden_layer = GRU(32)(hidden_layer)
    hidden_layer = Reshape((32,1))(hidden_layer)
    hidden_layer = GRU(64)(hidden_layer)
    #hidden_layer = GRU(64, activation = 'sigmoid')(hidden_layer)
    output_layer = Dense(output_shape, activation = 'sigmoid')(hidden_layer)
    #output_layer = Reshape((output_shape,))(output_layer)
    #output_layer = hidden_layer

    def loss_fn(y_true, y_pred):
        loss = 0.0
        loss += -tf.reduce_mean(y_true*tf.math.log(y_pred))
        loss += -tf.reduce_mean((1-y_true)*tf.math.log(1-y_pred))
        #__import__('IPython').embed()
        return loss

    model = Model(inputs = input_layer, outputs = output_layer)
    model.compile(
        optimizer = 'adam',
        loss = loss_fn,
        metrics = ['mse'],
    )
    return model


batch_size = 10

model = build_model(batch_size = batch_size)

epoch = 0

while True:

    features, labels = get_batch(batch_size = batch_size)

    model.train_on_batch(features, labels)

    epoch += 1

    if epoch % 20 == 0:

        features, y_true = get_unit_batch(0b010101010101010101)
        y_pred = model.predict(features)
        print(f"y_true: {y_true}")
        print(f"y_pred: {y_pred}")

# now do this a bunch in parallel with a producer and consumer
# queue and see if a deep network can predict how to invert
# a nonzero amount of the hash's mapping.

