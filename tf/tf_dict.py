#!/usr/bin/env python3

import tensorflow as tf

class tf_dict:

    def __init__(self, d: dict, empty=-1):
        keys = list(d.keys())
        vals = list(d.values())
        ktensor = tf.constant(keys)
        vtensor = tf.constant(vals)
        kv = tf.lookup.KeyValueTensorInitializer(ktensor, vtensor)
        self.table = tf.lookup.StaticHashTable(kv, default_value=empty)
        self.dict = d

    def __getitem__(self, q):
        print(q)
        q = tf.constant(q)
        return self.table.lookup(q)

    def __repr__(self):
        clsname = self.__class__.__name__
        return f"{clsname}({self.dict})"


if __name__ == '__main__':
    d = tf_dict({'a':1, 'b':2, 'c':3})
    d['a']
    d['a', 'b']
    d[['a', 'b']]
    d[[['a', 'b']]]

