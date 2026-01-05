#!/usr/bin/env python3

import numpy as np
from qutip import Qobj, basis, sigmax, sigmay, sigmaz
X = sigmax
Y = sigmay
Z = sigmaz

class SpinHalf:
    def __init__(self, state_vector=None):
        if state_vector is None:
            self.state = basis(2, 0)  # Initialize to |0> state by default
        else:
            self.state = Qobj(state_vector)

    def set_spin(self, direction, value):
        eigenstates = direction.eigenstates()
        self.state = eigenstates[1][value]

    def get_component(self, direction):
        return self.state.dag() * direction * self.state

    def get_spin(self, direction):
        probability = (self.state.dag() * direction * self.state).norm() ** 2
        probability = round(probability, 4)
        return probability

    def probs(self):
        return (self.get_component(X()), self.get_component(Y()), self.get_component(Z()))

self = SpinHalf()

self.set_spin(Z(), 1)
print("Spin in x direction:", self.get_spin(X()))
print("Spin in y direction:", self.get_spin(Y()))
print("Spin in z direction:", self.get_spin(Z()))
print('='*42)

self.set_spin(Z(), 0)
print("Spin in x direction:", self.get_spin(X()))
print("Spin in y direction:", self.get_spin(Y()))
print("Spin in z direction:", self.get_spin(Z()))
print('='*42)

self.set_spin_to(X() + Y(), 0)
print("Spin in x direction:", self.get_spin(X()))
print("Spin in y direction:", self.get_spin(Y()))
print("Spin in z direction:", self.get_spin(Z()))
print('='*42)

self.set_spin_to(X() - Y(), 1)
print("Spin in x direction:", self.get_spin(X()))
print("Spin in y direction:", self.get_spin(Y()))
print("Spin in z direction:", self.get_spin(Z()))
print('='*42)

operator = X()
operator.eigenstates()

self.get_component(X())

self.set_spin(Z(), 1)
print("Spin in x direction:", self.get_component(X()))
print("Spin in y direction:", self.get_component(Y()))
print("Spin in z direction:", self.get_component(Z()))
print('='*42)

