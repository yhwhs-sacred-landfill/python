#!/usr/bin/env python

import sympy
from sympy.physics.matrices import mgamma as gamma

# Symbolic gamma matrices
gamma0 = gamma(0)
gamma1 = gamma(1)
gamma2 = gamma(2)
gamma3 = gamma(3)

# Example of a spinor as a 4-component Sympy Matrix
psi = sympy.MatrixSymbol('psi', 4, 1)
