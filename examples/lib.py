#!/usr/bin/env python

# A library of functions I've written with no imports

# Lists: Unary operations
# f :: (Num a) => [a] -> [a]

def where(A):
    return [i for i in range(len(A)) if A[i]]

def unwhere(A, n):
    x = [0]*n
    for t in A: x[t] = 1
    return x

# Lists: Binary operations
# f :: (Num a) => [a] -> [a] -> [a]

def add(A, B):
    return [a+b for (a,b) in zip(A,B)]

def sub(A, B):
    return [a-b for (a,b) in zip(A,B)]

def mul(A, B):
    return [a*b for (a,b) in zip(A,B)]


# computed from the functions below
pi = 3.141592643589
e  = 2.718281828459

# quicksort
def qs(L):
    if len(L) <= 1:
        return L
    elif (len(L) == 2) & (L[0] > L[1]):
        L.reverse()
        return L
    else: 
        mid = L[round(len(L)/2)]
        l = [ x for x in L if x <  mid ]
        m = [ x for x in L if x == mid]
        r = [ x for x in L if x >  mid ]
        return qs(l) + m + qs(r)

# factorial
def fac(n):
    x = 1
    for i in range(1,n+1):
        x *= i
    return x

# e
def _e(terms=18):
    e = 0
    for n in range(terms):
        e += 1/fac(n)
    return e

# pi
def _pi(terms=int(1e8)):
    x = 0
    for n in range(terms):
        x += (-1)**n/(2*n+1)
    return 4*x

# exponential
def exp(x):
    return e**x

# gaussian
def gau(x, m = 0, s = 1):
    return ((2*pi*s**2)**(-1/2))*exp((x-m)**2/(2*s**2))

# return polynomial given list of coefficients
def poly(L):
    def f(x):
        return sum( [ L[n]*(x**n) for n in range(len(L)) ] )
    return f

# polynomial integration: list of coeffs -> integral representation,
# where the integral may be represented as a list or a function.
def polyint(L, const=0.0, out='list'):
    integral = [const] + [ (1/(n+1))*L[n] for n in range(len(L)) ]
    if out == 'list':
        return integral
    elif out == 'func':
        return poly(integral)
    else:
        raise ValueError("Usage: out = [list|func]")
