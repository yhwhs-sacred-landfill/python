#!/usr/bin/python3

import numpy as np
import scipy.misc
from PIL import Image


img = Image.open('edge-detection.jpg')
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

    convolution_clipped = np.clip(convolution, 0, 255)

    return convolution_clipped

# kernel for convolution (these are three edge detection filters)
edge_kernel_1 = np.array([[ 1, 0,-1],
                          [ 0, 0, 0],
                          [-1, 0, 1]])

# Note: this is a sum of the numerical approximations of
# the 2nd derivative in the x direction, and
# the 2nd derivative in the y direction, all
# represented as a matrix of coefficients.
# [f(v + dx) - f(v)] +
# [f(v - dx) - f(v)] +
# [f(v + dy) - f(v)] +
# [f(v - dx) - f(v)] =
# [f(v + dx) + f(x - dx) + f(v + dy) + f(v - dy) - 4*f(x)],
# which is essentially this:
edge_kernel_2 = np.array([[0, 1, 0],
                          [1,-4, 1],
                          [0, 1, 0]])

edge_kernel_3 = np.array([[-1,-1,-1],
                          [-1, 8,-1],
                          [-1,-1,-1]])

edge_detection_1 = convolve(data, edge_kernel_1)
edge_detection_2 = convolve(data, edge_kernel_2)
edge_detection_3 = convolve(data, edge_kernel_3)
edge_detection_4 = convolve(data, edge_kernel_4)
edge_detection_5 = convolve(data, edge_kernel_5)

scipy.misc.toimage(edge_detection_1).save('edge-detection-1.png')
scipy.misc.toimage(edge_detection_2).save('edge-detection-2.png')
scipy.misc.toimage(edge_detection_3).save('edge-detection-3.png')

scipy.misc.toimage(edge_detection_4).save('edge-detection-4.png')
scipy.misc.toimage(edge_detection_5).save('edge-detection-5.png')
