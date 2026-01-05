#!/usr/bin/python3

import tensorflow as tf

a = tf.Variable(tf.random.uniform((40, 30, 100, 80)))
b = tf.Variable(tf.random.uniform((40, 30, 80, 200)))
assert a.shape[-1] == b.shape[-2]
assert a.shape[:-2] == b.shape[:-2]
c = a @ b
print(f"c.shape is {c.shape}")
