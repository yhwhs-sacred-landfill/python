#!/usr/bin/env python3

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

class Gaussian:

    def __init__(self, mus , cov):
        self.mus = mus.reshape((-1, 1))
        self.cov = cov
        self.n = n = len(mus)
        assert cov.shape == (n, n), f"cov.shape is {cov.shape}"
        self.Z = (2*np.pi*np.linalg.det(cov))**(n/2)

    def __call__(self, xs):
        Z = self.Z
        mus = self.mus
        cov = self.cov
        n = self.n
        return (1/Z)*np.exp(-(xs-mus).T @ np.linalg.inv(cov) @ (xs-mus))

mus = np.array([2., 2.])
cov = np.array([
    [2., 0.1],
    [0.1, 1.],
])

gaussian = Gaussian(mus = mus, cov = cov)

u, s, v = np.linalg.svd(gaussian.cov)
