#!/usr/bin/env python3

import tensorflow as tf

def tf_function_example():

    @tf.function
    def tf_add_self(a):
        return a+a

    inty    = tf.Variable(3)
    floaty  = tf.Variable(4.2)
    stringy = tf.Variable('hey')

    print(tf_add_self(inty))
    print(tf_add_self(floaty))
    print(tf_add_self(stringy))

def tf_function_closure_stateful():

    obj = type('C', (), {'v': None})()

    @tf.function
    def g(x = None):
        # only create variables on first run
        if obj.v is None:
            obj.v = tf.Variable(1.0)

        if x is not None:
            return obj.v.assign_add(x)
        else:
            return obj.v

    print(g(0))
    print(g(0))
    print(g(0))
    print(g(1))
    print(g(1))
    print(g(1))


def tf_function_closure_stateful_2():

    def tf_generator(initial_value = 0):

        obj = tf.Variable(initial_value)

        first_run = True

        def g(increment = 1):

            nonlocal first_run

            if first_run:
                first_run = False
                return obj
            else:
                return obj.assign_add(increment)

        return g


    gen = tf_generator(5)
    print(gen())
    print(gen())
    print(gen())
    print(gen())
    print(gen())


def tensor_conditional_example():

    @tf.function
    def tf_tensor_if(x):
        while tf.reduce_sum(x) > 1:
            x_next = tf.tanh(x)
            tf.print(x, x_next)
            x = x_next
        return x

    print(tf_tensor_if(tf.linspace(0.0, 10.0, 10)))

