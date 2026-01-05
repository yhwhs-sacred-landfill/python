#!/usr/bin/python3

import os
import sys
import glob
import numpy as np
import pandas as pd
import tensorflow as tf

def tf_initialize_session(checkpoint_dir):

    """ Create a session and saver initialized from a checkpoint if found. """

    config = tf.ConfigProto()
    config.gpu_options.allow_growth = True

    checkpoint_dir = os.path.realpath(checkpoint_dir)
    checkpoint = tf.train.latest_checkpoint(checkpoint_dir)

    saver = tf.train.Saver()

    sess = tf.InteractiveSession(config = config)
    if checkpoint:
        saver.restore(sess, checkpoint)
    else:
        os.makedirs(checkpoint_dir, exist_ok = True)
        sess.run(tf.global_variables_initializer())
    return (sess, saver)


def tf_get_batch(X, y, batch_size = 500):
    dataset = tf.data.Dataset.from_tensor_slices((X, y))
    dataset = dataset.cache().shuffle(buffer_size = 1000).batch(batch_size)
    dataset = dataset.repeat().prefetch(1)
    next_op = dataset.make_one_shot_iterator().get_next()
    return next_op


def tf_silence():
    os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'


def tf_read_pb_file(pb_file, prefix = ''):

    """ Reads a tensorflow graph from a pb file """

    graph_def = tf.GraphDef()

    pb_bytes = open(pb_file, "rb").read()

    graph_def.ParseFromString(pb_bytes)

    with tf.Graph().as_default() as graph:
        tf.import_graph_def(graph_def, name = prefix)

    return graph


def tf_write_pb_file(filename, sess, output_names):

    """ Writes a tensorflow graph to a pb file """

    graph = sess.graph

    graph_def = graph.as_graph_def()

    frozen_graph_def = tf.graph_util.convert_variables_to_constants(
        sess,           # the session is used to get the weights
        graph_def,      # the graph_def is used to get the nodes 
        output_names    # used to select the useful nodes
    )

    with tf.gfile.GFile(filename, 'wb') as fp:
        fp.write(frozen_graph_def.SerializeToString())

