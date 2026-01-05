#!/usr/bin/env python3

import sympy
from sympy import Function, diff, symbols, dsolve, Eq, pde_separate, Derivative as D
from sympy.solvers.pde import pdsolve
from sympy.abc import x, y, t

def sympy_pde_example():
    f = Function('f')
    u = f(x, y)
    ux = u.diff(x)
    uy = u.diff(y)
    eq = Eq(1 + (2*(ux/u)) + (3*(uy/u)))
    pdsolve(eq)

def sympy_ode_example():
    k, v = symbols('k, v')
    f = Function('f')
    x = f(t)
    xt = x.diff(t)
    xtt = xt.diff(t)
    eq = Eq(xtt + v*xt + k*x)
    solution = dsolve(eq)
    print(solution)

def sympy_heat_equation():
    u, X, T = map(Function, 'uXT')
    cx, ct = symbols('cx, ct')
    uxx = D(u(x, t), x, 2)
    ut  = D(u(x, t), t, 1)
    eq = Eq(ut - uxx, 0)
    odes = pde_separate(eq, u(x, t), [X(x), T(t)], strategy='mul')
    eqx = Eq(odes[0], cx)
    eqt = Eq(odes[1], ct)
    solution_x = dsolve(eqx)
    solution_t = dsolve(eqt)
    print(solution_x)
    print(solution_t)

