#!/usr/bin/env python3

import tensorflow as tf
from tensorflow.keras.models import Model
from tensorflow.keras.layers import Input, Layer

def newvar(shape):
    return tf.Variable(tf.random.normal([shape]))


class Object:

    attributes = ['a', 'b', 'c']

    def __init__(self, name):
        self.name = name
        # each of these implements .think() -> Thought
        self.a = tf.random.normal(shape=[1])
        self.b = tf.random.normal(shape=[1])
        self.c = tf.random.normal(shape=[1])

    def features(self):
        return {name: getattr(self, name) for name in self.__class__.attributes}
        
    def input_shape(self):
        return len(self.attributes)

    def __repr__(self):
        return f"Objects({self.name}, {self.attributes})"



class LearnableAttention:

    def __init__(self, objects, kshape, vshape):
        self.objects = objects
        self.object_type = type(objects[0])
        self.features = {o.name: o.features() for o in objects}
        self.Wk = {attr: newvar(kshape) for attr in self.object_type.attributes}
        self.Wv = {attr: newvar(vshape) for attr in self.object_type.attributes}

    def keys(self):
        return {o.name: self.key(o) for o in self.objects}

    def key(self, obj):
        features = obj.features()
        return sum(self.Wk[attr]*features[attr] for attr in features)

    def values(self):
        return {o.name: self.value(o) for o in self.objects}

    def value(self, obj):
        features = obj.features()
        return sum(self.Wv[attr]*features[attr] for attr in features)

    def input_shape(self):
        return len(self.object_type.attributes)

    def attn(self, o):
        q = self.key(o)
        sims = {name: tf.exp(tf.reduce_sum(q*key)) for name, key in self.keys().items()}
        norm = tf.reduce_sum(list(sims.values()))
        attn = {name: sim/norm for name, sim in sims.items()}
        return attn

    def call(self, o):
        attn = self.attn(o)
        wvals = [attn[name]*value for name, value in self.values().items()]
        return sum(wvals)


objects = [Object(f"obj_{n}") for n in range(100)]
attention = LearnableAttention(objects, kshape=2, vshape=5)

o = objects[0]
attention.call(o)


THOUGHT_DIM = 1_000_000
lr = 1e-3

def inner(a,b):
    return tf.reduce_sum(a*b)

def norm(a):
    return tf.sqrt(inner(a,a))

def distance(a,b):
    return norm(b-a)


scale = (THOUGHT_DIM)**(1/2)
with tf.GradientTape(persistent=True) as tape:
    a = tf.random.normal([THOUGHT_DIM])/scale
    b = tf.random.normal([THOUGHT_DIM])/scale
    vars = a
    tape.watch(vars)
    i = inner(a, b)
    n = norm(a)
    d = distance(a, b)

grad_i = tape.gradient(i, vars)
grad_n = tape.gradient(n, vars)
grad_d = tape.gradient(d, vars)
print('grad(inner(a,b))', norm(grad_i))
print('grad(norm(a))', norm(grad_n))
print('grad(distance(a,b))', norm(grad_d))



