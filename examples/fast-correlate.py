#!/usr/bin/env python2

# NOTE: This was removed from the MDL theory after we no longer 
# needed it, but it's helpful, and I might need it in the future.

import numpy as np
from numpy.fft import fft, ifft

def slow_correlate(x, y):
    return np.correlate(x, y, mode='full')

def fast_correlate(x, y):
    Z = np.zeros(len(x)/2)
    X = np.concatenate((Z,x,Z))
    Y = np.concatenate((Z,y,Z))
    fx, fy = fft(X), fft(Y[::-1])
    fxfy = fx*fy
    xy = ifft(fxfy)
    xy = map(round, xy)
    L = len(xy)/2
    cor = xy[L:]+xy[:L-1]
    return np.array(cor)


# Essentially identical to fast_correlate, but I like this better
def fastcorrelate(x, y):
    Z = np.zeros(len(x)/2); X = np.concatenate((Z,x,Z)); Y = np.concatenate((Z,y,Z));
    fx, fy = fft(X), fft(Y[::-1])
    xy = ifft(fx*fy)
    xy = map(lambda a: round(a.real),xy)
    l = int(len(xy)/2)
    cor = np.concatenate((xy[l:], xy[:l-1]))
    return np.array(cor, int)


x = np.array([1,4,6,5,8,9,3,5,3,4,9,8,6,6,0,2])
y = np.array([8,8,3,3,5,8,5,6,1,1,4,2,8,9,6,4])

slow_correlate(x,y)
fast_correlate(x,y)

# t = Timer('slow_correlate(x,y)', 'from __main__ import x, y, slow_correlate')
# t.timeit()
# t = Timer('fast_correlate(x,y)', 'from __main__ import x, y, fast_correlate')
# t.timeit()
