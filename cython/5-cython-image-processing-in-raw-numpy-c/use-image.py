#!/usr/bin/env python3

import os
import numpy as np
import matplotlib.pyplot as plt

from Cython.Build import Cythonize
numpy_include = np.get_include()
os.environ['CFLAGS'] = f"""-I {numpy_include} -D NPY_NO_DEPRECATED_API"""
Cythonize.main(['-i', '-3', 'image.pyx'])

img = plt.imread('cat.png')

import image
out = image.convolution(img)

fig, axes = plt.subplots(nrows=2)

axes[0].imshow(img)
axes[1].imshow(out)
plt.show()
