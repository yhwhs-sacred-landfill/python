#!/usr/bin/python3

import tensorflow as tf

i = 3
j = 5
k = 7

R = tf.range(i*j*k)
A = tf.reshape(R, (i,j,k))
B = tf.reshape(R, (i,j,k))

tf.einsum('ijk->ikj', A) == tf.transpose(A, (0,2,1))

tf.reduce_sum(A) == tf.einsum('ijk->', A)

A_ijk = A
C_jki = tf.einsum('ijk->jki', A)

tf.einsum('ija,jai->ij', A_ijk, C_jki) == tf.einsum('ijk,ijk->ij', A, A)

A_tensor_A = tf.einsum('abc,def->abcdef', A, A)

M = tf.range(10)

tf.einsum('i,j->ij', M, M)
