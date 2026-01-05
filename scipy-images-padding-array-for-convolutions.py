#!/usr/bin/python3

# https://beckernick.github.io/convolutions/

import numpy as np

a = np.array([
    [1,2,3,2,1],
    [4,5,6,5,4],
    [7,8,9,8,7]
])

# https://docs.scipy.org/doc/numpy/reference/generated/numpy.pad.html
a_pad = np.pad(a, 1, 'constant')

# kernel for convolution
kernel = np.array([
    [4,0,0],
    [0,0,0],
    [0,0,-4]
])

result = np.zeros_like(a_pad)

for i in range(1, a_pad.shape[0] - 1):
    for j in range(1, a_pad.shape[1] - 1):
        result[i,j] = np.sum(a_pad[i-1:i+2, j-1:j+2] * kernel)

result = result[1:-1, 1:-1]
