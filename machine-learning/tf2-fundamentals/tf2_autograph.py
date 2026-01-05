#!/usr/bin/env python3

import tensorflow as tf

def fizzbuzz(n):
    words = []
    if n % 3 == 0: words.append('Fizz')
    if n % 5 == 0: words.append('Buzz')
    word = ''.join(words)
    return word if word else n

src = tf.autograph.to_code(fizzbuzz)
print(src)
