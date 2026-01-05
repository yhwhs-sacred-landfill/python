#!/usr/bin/env python3

import numpy as np
import tensorflow as tf
import tensorflow.keras.backend as K
from tensorflow.keras.layers import Input, Dense, Layer, Dropout
from tensorflow.keras.models import Model


def dropout_explanation_for_jonathan():

    """
    The kind of Dropout you'd been wanting fundamentally
    can't be implemented as a layer wrapper, because once
    the matmul of the previous layer has been performed,
    information has already been lost about which elements
    of the weight matrix contributed to each component sum.
    Therefore, this type of dropout has to be embedded in the
    layer itself, and not implemented as a post-layer wrapper.
    This lack of modularity is probably why it's less common.
    """

    n = 10
    rate = 0.5 # drop rate

    X = np.arange(n**2).astype(float).reshape(-1, n)

    # tf.nn.dropout applies to any matrix

    drop_all_independently = tf.nn.dropout(X, rate, noise_shape = X.shape)

    drop_across_batch = tf.nn.dropout(X, rate, noise_shape = (1, *X.shape[1:]))


class DenseWithSynapticDropout(Layer):

    """
        A dense layer with stochastic synaptic transmission.
        Provides an alternative regularization method to dropout.
    """

    def __init__(self,
                 output_dim,
                 drop_rate = 0.2,
                 skip_dropout_rescaling = True,
                 kernel_initializer = None,
                 **kwargs):

        self.output_dim = output_dim
        self.kernel_initializer = kernel_initializer
        self.drop_rate = drop_rate # individual synaptic failure rate
        self.skip_dropout_rescaling = skip_dropout_rescaling
        super().__init__(**kwargs)

    def build(self, input_shape):

        self.kernel = self.add_weight(
              name = 'kernel',
              shape = (input_shape[1], self.output_dim),
              initializer = self.kernel_initializer,
              trainable = True,
        )
        super().build(input_shape)

    def call(self, x):

        """

        From `tf.nn.dropout` docs:

        By default, each element is kept or dropped independently.
        If `noise_shape` is specified, it must be broadcastable
        to the shape of `x`, and only dimensions with
        `noise_shape[i] == shape(x)[i]` will make independent decisions.
        For example, if `shape(x) = [k, l, m, n]`
        and `noise_shape = [k, 1, 1, n]`, each batch and channel component
        will be kept independently and each row and column will be kept or not 
        kept together.
        """

        w = self.kernel
        drop_rate = self.drop_rate

        w_dropped = tf.nn.dropout(w, rate = drop_rate, noise_shape = w.shape)

        if self.skip_dropout_rescaling:
            # undo the default scaling behavior of tf.nn.dropout
            # see `help(tf.nn.dropout)`for details.
            w_dropped = (1 - drop_rate)*w_dropped

        self._last_kernel = w_dropped

        return x @ w_dropped


def build_model(X, drop_rate = 0.5):

    input_dim = X.shape[1]
    hidden_dim = input_dim
    output_dim = hidden_dim

    input_layer = Input(shape = (input_dim,), name = 'input')

    hidden_layer_1 = Dense(
        hidden_dim,
        kernel_initializer = 'identity',
        name = 'hidden',
    )(input_layer)

    hidden_layer_2 = DenseWithSynapticDropout(
        hidden_dim,
        drop_rate = drop_rate,
        kernel_initializer = tf.keras.initializers.constant(1),
        name = 'dropout',
    )(hidden_layer_1)

    output_layer = Dense(
        output_dim,
        kernel_initializer = 'identity',
        name = 'output',
    )(hidden_layer_2)

    model = Model(inputs = input_layer, outputs = output_layer)

    return model


input_dim = 10

X = np.arange(input_dim**2).reshape(-1, input_dim).astype(float)

synaptic_failure_rates = (0.00, 0.10, 0.25, 0.50)

for rate in synaptic_failure_rates:
    model = build_model(X, drop_rate = rate)
    y = model(X)
    kernel = model.get_layer('dropout')._last_kernel
    print(f"{'='*42}\n")
    print(f"With dropout rate {rate}, model(X) is:\n{y}\n")
    print(f"Kernel after synaptic failure with rate {rate} was:\n{kernel}\n")


