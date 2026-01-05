#!/usr/bin/python3

import scipy.stats

# a normal random variable
x = scipy.stats.norm(loc = 10, scale = 2)

m = x.expect()
print(f"Random variable's mean is: {m}")

s = x.std()
print(f"Random variable's std is: {s}")

v = x.moment(2) - x.moment(1)**2
print(f"Random variable's var is: {v}")

