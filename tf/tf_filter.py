#!/usr/bin/env python3

__all__ = [
    'tf_filter',
    'Filter',
]

import tensorflow as tf
from tensorflow.keras.models import Model
from tensorflow.keras.layers import Input, Layer


@tf.function
def tf_filter(tensor, func):
    length = tf.shape(tensor)[0]
    ta = tf.TensorArray(
        dtype=tensor.dtype,
        size=0,
        dynamic_size=True,
    )
    n = 0
    for k in tf.range(length):
        t = tensor[k]
        if func(t):
            ta = ta.write(n, t)
            n += 1
    return ta.stack()


class Filter(Layer):
    def __init__(self, func, compile=False):
        super().__init__()
        if compile:
            func = tf.function(func)
        self.func = func

    def call(self, x):
        return tf_filter(x, self.func)


@tf.function(jit_compile=True)
def increasing(x):
    max = tf.cast(float('-inf'), x.dtype)
    result = True
    for c in x:
        if c >= max:
            max = c
        else:
            result = False
            break
    return result


def example_with_keras():
    t = tf.constant([
        [0,1,2],
        [1,2,3],
        [3,4,5],
        [0,0,0],
        [5,4,3],
        [3,2,1],
        [2,1,0],
    ])
    t = tf.cast(t, tf.float64)

    inputs = Input(3)
    filter = Filter(increasing)
    outputs = filter(inputs)
    model = Model(inputs, outputs)
    return model(t)


def example_with_tf_function():
    t = tf.constant([
        [0,1,2],
        [1,2,3],
        [3,4,5],
        [0,0,0],
        [5,4,3],
        [3,2,1],
        [2,1,0],
    ])
    t = tf.cast(t, tf.float64)
    s = tf_filter(t, increasing)
    return s

