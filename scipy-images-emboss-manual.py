#!/usr/bin/python3

import numpy as np
import scipy.misc
from PIL import Image

img = Image.open('test.png')
img.load()
data = np.asarray(img, dtype = "int32")

def convolve(array, kernel):

    # https://docs.scipy.org/doc/numpy/reference/generated/numpy.pad.html
    array_padded = np.pad(array, 1, 'constant')

    convolution_padded = np.zeros_like(array_padded)

    for i in range(1, array_padded.shape[0] - 1):
        for j in range(1, array_padded.shape[1] - 1):
            convolution_padded[i,j] = np.sum(array_padded[i-1:i+2, j-1:j+2] * kernel)

    convolution = convolution_padded[1:-1, 1:-1]

    return convolution


# kernel for convolution (this is the "emboss" filter)
kernel = np.array([
    [4,0,0],
    [0,0,0],
    [0,0,-4]
])

data[:,:,0] = convolve(data[:,:,0], kernel)
data[:,:,1] = convolve(data[:,:,1], kernel)
data[:,:,2] = convolve(data[:,:,2], kernel)

scipy.misc.toimage(data).save('iem.png')
