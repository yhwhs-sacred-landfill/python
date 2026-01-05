#!/usr/bin/env python3

import os
import sys
import random
import tempfile
import subprocess
import numpy as np
import pandas as pd
import multiprocessing as mp
import matplotlib.pyplot as plt

import tensorflow as tf
from tensorflow.keras import backend
from tensorflow.keras import layers
from tensorflow.keras import models
from tensorflow.keras import losses
from tensorflow.keras import optimizers
from tensorflow.keras import models

os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'

def get_lines():
    saved_dir = os.getcwd()
    os.chdir(os.getenv('PEOPLE'))
    p = subprocess.run(
        ['find', '.'],
        stdout = subprocess.PIPE
    )
    cmd_output = p.stdout.decode()
    lines = cmd_output.splitlines()
    os.chdir(saved_dir)
    return lines

def build_model(num_hidden, num_features, num_rnn_layers):

    input_layer = layers.Input(shape = (None, num_features))

    # multi-rnn cell
    #cells = [layers.GRUCell(num_hidden) for _ in range(num_rnn_layers)]
    #rnn_layer = layers.RNN(cells, return_sequences = True)(input_layer)

    rnn_layer = layers.GRU(num_hidden, return_sequences = True)(input_layer)

    output_layer = layers.Dense(num_features, activation='softmax')(rnn_layer)
    model = models.Model(inputs = input_layer, outputs = output_layer)
    optimizer = optimizers.Adam(learning_rate = 1e-3)
    model.compile(
        optimizer,
        'categorical_crossentropy',
        metrics = ['accuracy']
    )
    return model


def generate_batches(batch_size = 100):
    dataset = tf.data.TextLineDataset(filename)
    dataset = dataset.repeat().shuffle(1024).batch(batch_size)
    for item in dataset:
        ragged = tf.strings.unicode_decode(item, 'UTF-8')
        maxlen = tf.reduce_max(ragged.row_lengths())
        onehot_list = [tf.one_hot(r, NUM_FEATURES) for r in ragged.to_list()]
        onehot_batch = tf.stack(
            [tf.pad(x, [[0,maxlen-len(x)], [0,0]]) for x in onehot_list]
        )
        yield onehot_batch


def onehot_to_dense(onehot):
    return tf.argmax(onehot, axis = 2)


def generate(model, seed, n):
    ragged_list = tf.strings.unicode_decode(seed, 'UTF-8').to_list()
    onehot_batch = tf.one_hot(ragged_list, NUM_FEATURES)
    y_pred = model(onehot_batch)

    input_slots = onehot_batch[:, :, :]
    for _ in range(n):
        next_block = model(input_slots)
        next_slot = next_block[:, -1:, :]
        input_slots = tf.concat([input_slots, next_slot], axis = 1)
    outputs = input_slots

    chars = []
    one_char_tensors = tf.split(outputs, outputs.shape[1], axis = 1)
    for output in one_char_tensors:
        dense = onehot_to_dense(output)
        dense = tf.cast(dense, tf.int32)
        char = tf.strings.unicode_encode(
            dense, 'UTF-8'
        )[0].numpy().decode()
        chars.append(char)
    ret = ''.join(chars)
    return ret


if os.path.exists('lines.txt'):
    filename = 'lines.txt'
    text = open(filename).read()
    lines = text.splitlines()
else:
    lines = get_lines()
    text = '\n'.join(lines)
    filename = 'lines.txt'
    with open(filename, 'w') as fp:
        fp.write(text)

batch_size = 20
num_chars = len(set(text)) + 1 # add 1 for 0 byte
NUM_LINES = len(lines)
#NUM_TIMESTEPS = 40
NUM_FEATURES = num_chars
NUM_HIDDEN = 500
NUM_RNN_LAYERS = 1

try:
    model = tf.keras.models.load_model('rnn.h5')
except:
    model = build_model(NUM_HIDDEN, NUM_FEATURES, NUM_RNN_LAYERS)

# at load time:
# model = tf.keras.models.load_model('rnn.h5')
# generate(model, ['./mei-mei/eu'], 60)

# idea for generation step:
# tf.distributions.Categorical(logit / temperature).sample()
# That's not in tf2 anymore. Let's replace it with:
# multinoulli(ps) = np.random.multinomial(1, ps)


batches = generate_batches(batch_size = batch_size)
for batch_num, onehot_batch in enumerate(batches):
    batch  = onehot_batch[:, :-1, :]
    y_true = onehot_batch[:, +1:, :]
    loss, *metrics = model.train_on_batch(batch, y_true)
    print(f"Finished batch number: {batch_num}")
    if batch_num % 100 == 0:
        print(f"Trained on batch: loss is {loss}")
        print(f" * batch shape was: {batch.shape}")
        print(f" * y_true shape was: {y_true.shape}")
        gen = generate(model, [random.choice(lines)[:30]], 100)
        print(f" * model generated: {gen}")

model.save('rnn.h5')
