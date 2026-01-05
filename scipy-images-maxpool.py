#!/usr/bin/python3.6

import numpy as np
import scipy.misc
from PIL import Image

img = Image.open('test.png')
img.load()
data = np.asarray(img, dtype = "int32")

def max_pool(array):

    # https://docs.scipy.org/doc/numpy/reference/generated/numpy.pad.html
    array_padded = np.pad(array, 1, 'constant')

    maxpool_padded = np.zeros_like(array_padded)

    for i in range(1, array_padded.shape[0] - 1):
        for j in range(1, array_padded.shape[1] - 1):
            maxpool_padded[i,j] = np.max(array_padded[i-1:i+2, j-1:j+2])

    maxpool = maxpool_padded[1:-1, 1:-1]

    return maxpool


data[:,:,0] = max_pool(data[:,:,0])
data[:,:,1] = max_pool(data[:,:,1])
data[:,:,2] = max_pool(data[:,:,2])

scipy.misc.toimage(data).save('iem.png')
