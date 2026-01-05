#!/usr/bin/python3

import matplotlib.pyplot as plt
from numpy.random import normal, uniform

gaussians = normal(size=1000)
uniforms  = uniform(low=-3, high=3, size=1000)

plt.hist(gaussians, bins=20, histtype='stepfilled', 
         normed=True, color='b', label='Gaussian')

plt.hist(uniforms, bins=20, histtype='stepfilled', 
         normed=True, color='r', alpha=0.5, label='Uniform')

plt.title("Gaussian/Uniform Histogram")
plt.xlabel("Value")
plt.ylabel("Probability")
plt.legend()
plt.show()
