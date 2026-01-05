#!/usr/bin/env python

# Schwarzschild radius of the Earth
G = 6.6743e-11  # m^3 kg^-1 s^-2
M = 5.9722e24   # kg
c = 299_792_458 # m / s

r = 2*G*M/(c**2)
print(f"{r} meters")
