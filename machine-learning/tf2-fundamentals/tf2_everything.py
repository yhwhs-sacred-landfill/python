#!/usr/bin/env python3

import functools
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

import tensorflow as tf
import tensorflow.keras.layers as layers
import tensorflow.keras.models as models
import tensorflow.keras.activations as activations

from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split


def examples_basics():

    # tf.abs
    tf.abs([-3, 1, -4]).numpy() # array([3, 1, 4], dtype=int32)

    # tf.add
    a = tf.constant(2.2, shape = (3,4))
    b = tf.random.normal(shape = (3,4))
    c = tf.add(a, b, name = 'add')

    a = tf.constant([10, 20, 30, 40], dtype = tf.float32) # (4,) + (3,4)
    b = tf.random.normal(shape = (3,4))
    c = tf.add(a, b, name = 'add')

    a = tf.constant([[10, 20, 30, 40]], dtype = tf.float32) # (1,4) + (3,4)
    b = tf.random.normal(shape = (3,4))
    c = tf.add(a, b, name = 'add')

    a = 10 * tf.range(1., 5) # a = array([10., 20., 30., 40.])
    b = tf.random.normal(shape = (3,4))
    c = tf.add(a, b, name = 'add')

    # tf.random.categorical
    logits = [[1., -1., 2.]] # (batch_size, num_samples)
    a = tf.random.categorical(logits, num_samples = 3)


def examples_media():

    # tf.audio.decode_wav
    wav = tf.audio.decode_wav(open('brack-people.wav', 'rb').read())
    audio, sample_rate = wav
    reversed_audio = audio[::-1,:]
    new_wav = tf.audio.encode_wav(reversed_audio, sample_rate).numpy()
    with open('brack-people-reversed.wav', 'wb') as fp:
        fp.write(new_wav)


def examples_axis_subtlety():
    
    # tf.nn.softmax: goes across *last* axis by default.
    logits = tf.constant([[1,2,3],[1,3,6],[1,4,8]], dtype = tf.float32)
    softmax = tf.nn.softmax(logits)
    assert np.all(softmax.numpy().sum(axis = 1) == np.tile(1.0, 3))

    logits = tf.constant([[1,2,3],[1,3,6],[1,4,8]], dtype = tf.float32)
    softmax = tf.nn.softmax(logits, axis = 1)
    assert np.all(softmax.numpy().sum(axis = 1) == np.tile(1.0, 3))

    logits = tf.constant([[1,2,3],[1,3,6],[1,4,8]], dtype = tf.float32)
    softmax = tf.nn.softmax(logits, axis = 0)

    # tf.argmax: goes across axis *0* by default
    argmax = tf.argmax([[1,2,3],[4,3,2],[2,8,5]], axis = 1)
    assert np.all(argmax.numpy() == [2,0,1])

    argmax = tf.argmax([[1,2,3],[4,3,2],[2,8,5]], axis = 0)
    assert np.all(argmax.numpy() == [1,2,2])

    argmax = tf.argmax([[1,2,3],[4,3,2],[2,8,5]])
    assert np.all(argmax.numpy() == [1,2,2])

    # tf.cumsum and tf.exp: go across axis *0* by default
    from jlib import load_daily, sunglasses
    df = sunglasses(load_daily('TQQQ'), logdiffs = True)
    cs = tf.exp(tf.cumsum(df.values, exclusive = True)).numpy()
    dd = pd.DataFrame(cs, index = df.index, columns = df.columns)
    dd.plot()
    plt.show()

    # tf.nn.softplus: goes across no axis, it's a pointwise operation
    # softplus: `log(exp(features) + 1)`
    xs = tf.range(-10, 10, 0.1).numpy()
    ys = tf.nn.softplus(xs).numpy()
    plt.plot(xs, ys)
    plt.show()

    # tf.nn.softsign: goes across no axis, it's a pointwise operation
    # softsign: `features / (abs(features) + 1)`
    xs = tf.range(-10, 10, 0.1).numpy()
    ys = tf.nn.softsign(xs).numpy()
    plt.plot(xs, ys)
    plt.show()

    # tf.losses.cosine_similarity
    a = tf.random.normal(shape = (3,4,5))
    b = tf.random.normal(shape = (3,4,5))
    c = tf.losses.cosine_similarity(a, b) # goes across axis -1 by default
    c = tf.losses.cosine_similarity(a, b, axis = 1)

    a = tf.reshape(tf.range(0, 60., +1), shape = (3,4,5)).numpy()
    b = tf.reshape(tf.range(60, 0., -1), shape = (3,4,5)).numpy()
    a[1, :, 3] = [42,42,42,42]
    b[1, :, 3] = [42,42,42,42]
    a = tf.constant(a)
    b = tf.constant(b)
    c = tf.losses.cosine_similarity(a, b, axis = 1)
    # now the cosine_similarity will have a "1" in the (1, 3) slot.
    assert c[1,3].numpy() == 1


def example_graph_mode_using_tf_function():

    @tf.function
    def squared_relu(x):
        if x > 0:
            x = x * x
        else:
            x = 0
        return x

    assert squared_relu(+3).numpy() == 9
    assert squared_relu(-3).numpy() == 0

    original_func = squared_relu.python_function
    assert original_func(+3) == 9
    assert original_func(-3) == 0

    # we can recover the original function's source code if needed
    import inspect
    print(inspect.getsource(original_func))
    print(inspect.getsource(squared_relu)) # same


def examples_gradient_tape():

    # gradient tape example 1:
    x = tf.constant(3.0)

    with tf.GradientTape() as g:
        g.watch(x)
        y = x * x

    dy_dx = g.gradient(y, x) # Will resolve to 6.0
    print(dy_dx.numpy())


    # gradient tape example 2: batch_jacobian

    with tf.GradientTape(persistent = True) as g:
      x = tf.constant([[1, 2], [3, 4]], dtype=tf.float32)
      g.watch(x)
      y = x @ x

    gradient = g.gradient(y, x) # shape (2, 2)
    jacobian = g.jacobian(y, x) # shape (2, 2, 2, 2)
    batch_jacobian = g.batch_jacobian(y, x) # shape (2, 2, 2)



def examples_keras_models():

    # save and load a model

    # mess with model internals

    (x_train, y_train), (x_test, y_test) = \
        tf.keras.datasets.fashion_mnist.load_data()

def example_dropout():

    x = np.ones((1, 10))
    input  = tf.keras.layers.Input(shape = (10,))
    hidden = tf.keras.layers.Dense(10)
    drop   = tf.keras.layers.Dropout(0.5)(input_layer)


def examples_keras_layers():

    pass


