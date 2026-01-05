#!/usr/bin/env python

import numpy as np
import matplotlib
import matplotlib.pyplot as plt
from numpy import sqrt, pi, exp

dt = 0.1

def Exp(t,r):
    return r*exp(-r*t)

def Norm(x,m,s):
    return ((2*pi*s**2)**(-1/2))*exp(-(x-m)**2/(2*s**2))


# Graph an exponential distribution (histogram & curve)
t  = np.arange(0, 10, dt)
y = Exp(t, 1)
plt.bar(t, y, dt, color="r" ); plt.show()
plt.plot(t, y); plt.show()


# Graph a normal distribution (histogram & curve)
m = 0
s = 1
t = np.arange(-4, 4, dt)
y = Norm(t, m, s)
plt.bar(t, y, dt, color="r"); plt.show()
plt.plot(t, y); plt.show()


# Sample from a normal distribution, and make histogram from samples
samples=1000000
data = np.random.normal(loc=m, scale=s, size=samples)
plt.hist(data, bins=100, normed=True); plt.show()


# Plot histogram & distribution that generated it on the same axes
plt.hist(data, bins=100, normed=True)
plt.plot(t, y, linewidth=2)
plt.show()


#####################################################################
### Using closures, we can make a wrapper that shows plots by default
def bar(*args, **kwargs):
    plt.bar(*args, **kwargs)
    plt.show()

def plot(*args, **kwargs):
    plt.plot(*args, **kwargs)
    plt.show()

bar(t, y, dt, color="r")
plot(t, y)
