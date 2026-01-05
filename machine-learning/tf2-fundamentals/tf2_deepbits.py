#!/usr/bin/env python3

import math
import random
import tensorflow as tf
import multiprocessing as mp
import matplotlib.pyplot as plt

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
    return n**2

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

    return (features_batch, labels_batch)

def generate_batches(batch_size):
    while True:
        features_batch, labels_batch = get_batch(batch_size = batch_size)
        yield (features_batch, labels_batch)

from tensorflow.keras.layers import Input, Dense
from tensorflow.keras.models import Model

batch_size = 10
inputs = list(range(0, 10**2))
features, labels = get_batch(batch_size = batch_size)
input_shape = features.shape[1]
output_shape = labels.shape[1]
hidden_shape = 5*int((input_shape + output_shape) / 2)

leaky_relu = lambda x: tf.keras.activations.relu(x, alpha = 0.2)

input_layer = Input(shape = (input_shape,))
hidden_layer = Dense(hidden_shape, activation = leaky_relu)(input_layer)
hidden_layer = Dense(hidden_shape, activation = leaky_relu)(hidden_layer)
hidden_layer = Dense(hidden_shape, activation = leaky_relu)(hidden_layer)
hidden_layer = Dense(hidden_shape, activation = leaky_relu)(hidden_layer)
output_layer = Dense(output_shape, activation = 'sigmoid')(hidden_layer)

def hash_loss(y_true, y_pred):
    crossentropy_loss = -tf.reduce_mean(y_true*tf.math.log(y_pred + 1e-8))
    #entropy = -tf.reduce_mean(tf.math.log(y_pred))
    loss = crossentropy_loss
    return loss

model = Model(inputs = input_layer, outputs = output_layer)
model.compile(
    optimizer = 'adam',
    loss = hash_loss,
    metrics = ['mse'],
    #metrics = ['accuracy', 'categorical_accuracy', 'kullback_leibler_divergence', 'binary_accuracy', 'cosine_similarity'],
)
model.fit_generator(
    generate_batches(batch_size),
    steps_per_epoch = 100,
    epochs = 10**6,
)

# now do this a bunch in parallel with a producer and consumer
# queue and see if a deep network can predict how to invert
# a nonzero amount of the hash's mapping.

