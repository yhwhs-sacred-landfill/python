#!/usr/bin/python3

import os
import sys
import numpy as np
import tensorflow as tf

from tensorflow.keras import models
from tensorflow.keras import layers

def difficult_loss_example():
    xs = np.linspace(-50.0, +70.0, 1000)
    x_min = 17
    ys = 10*np.sin(5*xs) + 0.3*(xs-x_min)**2
    plt.plot(xs,ys)
    plt.show()


def difficult_loss(x, amplitude=10, frequency=5, quadratic=0.3, x_min = 17):
    loss = amplitude*tf.sin(frequency*x) + (quadratic)*(x-x_min)**2
    return loss


class Model:

    def __init__(self, value):
        self.variable = tf.Variable(value)
        self._trainable_variables = [self.variable]

    def call(self, *args):
        return self(*args)

    def __call__(self, *args):
        return self.variable

    def get_loss(self):
        return difficult_loss(self.variable)

    def get_loss_and_gradients(self):

        with tf.GradientTape() as tape:
            variable = self.variable
            tape.watch([variable])
            loss = difficult_loss(variable)

        gradients = tape.gradient(loss, [variable])

        return (loss, gradients)

    @property
    def trainable_variables(self):
        return self._trainable_variables

model = Model(-42.0)

w = 1.20
scales = [(1 + w)**n for n in range(-10, 10+1)]
scales = [+s for s in scales] + [-s for s in scales]
learning_rate = 0.01
learning_rates = [learning_rate * scale for scale in scales]

loss, gradients = model.get_loss_and_gradients()

candidate_models = []
for learning_rate in learning_rates:
    variables = [
        (variable - learning_rate*gradient)
        for variable, gradient in
        zip(model.trainable_variables, gradients)
    ]
    candidate_model = Model(variables[0]) # in general, don't index
    candidate_models.append(candidate_model)

vars_and_losses = {m.variable :  m.get_loss() for m in candidate_models}
ranked_vars_and_losses = sorted(
    vars_and_losses.items(),
    key = lambda pair: pair[1]
)
best = ranked_vars_and_losses[0]
model = Model(best[0])

