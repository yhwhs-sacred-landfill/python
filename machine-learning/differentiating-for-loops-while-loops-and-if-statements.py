#!/usr/bin/env python3

import numpy as np
import tensorflow as tf
import matplotlib.pyplot as plt

"""
The primary prerequisite for differentiable computation is
programmable syntax.

The fundamental starting point of differentiable computation is
using that programmable syntax to implement a new kind of variable:
variables that *know which operations are being done to them.*

Once a variable knows the computations into which it is entering,
it has not only a numerical view of the computations being performed on it,
but also a *symbolic* view of those operations which it had previously lacked.

Once a variable can observe the operations it enters into, it is possible
for the variable itself to track derivatives with respect to itself of other
combinations into which it has entered.

Having done this, derivatives can be computed as a side effect of computation.

By simply then feeding a variable into a measure of quality, the variable knows
how to change itself in order to make that measure of quality better.

This is where the boundary between traditional computer science and machine learning disappears. The resulting ways of thinking are giving rise to a new approach to interacting with machines that compute, an approach deserving of the name "software 2.0."
"""

def example_derivative_of_if_statement():

    def if_statement(x):
        if x < 0:
            y = +(1/2)*(x**2 - 10)
        else:
            y = -(1/2)*(x**2 - 10)
        return y

    history = []

    xs = tf.linspace(-5.0, 5.0, 100, name = 'xs')

    for x in xs:

        with tf.GradientTape(persistent = True) as tape:

            tape.watch(x)

            y = if_statement(x)

        g = tape.gradient(y, x)

        history.append((x, y, g))

        print(f"x is {x.numpy():.02f}, gradient is {g:.02f}")


    xs, ys, gs = zip(*history)

    plt.plot(xs, ys, '.',  color='b', alpha=0.5, label='If statement output')
    plt.plot(xs, gs, '--', color='g', alpha=0.5, label='If statement gradient')
    plt.title(f"Derivative of an if statement.")
    plt.legend()
    plt.show()


def example_derivative_of_for_loop():

    def for_loop(x):
        y = x
        for n in range(3):
            y *= x
        return y

    history = []

    xs = tf.linspace(0.0, 2.0, 100, name = 'xs')

    for x in xs:

        with tf.GradientTape(persistent = True) as tape:

            tape.watch(x)

            y = for_loop(x)

        g = tape.gradient(y, x)

        history.append((x, y, g))

        print(f"x is {x.numpy():.02f}, gradient is {g}")


    xs, ys, gs = zip(*history)

    plt.plot(xs, ys, '.',  color='b', alpha=0.5, label='For loop output')
    plt.plot(xs, gs, '--', color='g', alpha=0.5, label='For loop gradient')

    plt.title(f"Derivative of a for loop.")
    plt.legend()
    plt.show()


def example_derivative_of_while_loop():

    def while_loop(x):
        y = x
        k, n = 0, 100
        while k < n:
            y = x**y    # tetration: x^(x^(x^(x^(...))))
            k += 1
        return y

    history = []

    e = tf.math.exp(1.0)

    xs = tf.linspace(1/e, e, 100, name = 'xs')

    for x in xs:

        with tf.GradientTape(persistent = True) as tape:

            tape.watch(x)

            y = while_loop(x)

        g = tape.gradient(y, x)

        history.append((x, y, g))

        print(f"x is {x.numpy():.02f}, gradient is {g}")


    xs, ys, gs = zip(*history)

    plt.plot(xs, ys, '.',  color='b', alpha=0.5, label='While loop output')
    plt.plot(xs, gs, '--', color='g', alpha=0.5, label='While loop gradient')

    plt.title(f"Derivative of a while loop.")
    plt.legend()
    plt.show()


example_derivative_of_if_statement()
example_derivative_of_while_loop()
example_derivative_of_for_loop()

