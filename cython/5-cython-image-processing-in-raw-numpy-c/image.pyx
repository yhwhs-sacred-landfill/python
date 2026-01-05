cimport numpy as np
import numpy as np
from cython cimport floating

np.import_array()

def convolution(img):

    cdef double[:, :, ::1] a = np.asarray(img, dtype=np.double)
    out = np.zeros(img.shape, dtype=np.double)
    cdef double[:, :, ::1] b = out

    cdef np.npy_intp i, j, k

    for i in range(1, a.shape[0]-1):
        for j in range(1, a.shape[1]-1):
            for k in range(0, a.shape[2]):

                b[i, j, k] = (a[i, j, k]
                           + 0.250 * (a[i-1, j, k] + a[i+1, j, k]
                                    + a[i, j-1, k] + a[i, j+1, k])
                           + 0.125 * (a[i-1, j-1, k] + a[i-1, j+1, k]
                                    + a[i+1, j-1, k] + a[i+1, j+1, k])
                             ) / 2.5

    return out

