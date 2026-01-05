#!/usr/bin/python3

import collections
import numpy as np
import matplotlib.pyplot as plt

import gmpy2
from gmpy2 import mpfr

plt.ioff()

#xs = np.logspace(-7, 7, 1000)
xs = np.linspace(-1000, 1000, 10000)

ys = {}


Bitallocation = collections.namedtuple(
    'Bitallocation',
    ['num_total_bits', 'num_exponent_bits', 'num_significand_bits', 'emax', 'emin']
)

def iter_all_bit_allocations(max_num_total_bits):
    for num_total_bits in range(1, max_num_total_bits):
        yield from iter_bit_allocations(num_total_bits)

def iter_bit_allocations(num_total_bits):
    for num_significand_bits in range(1, num_total_bits):
        num_exponent_bits = num_total_bits - num_significand_bits
        emax = 2**(num_exponent_bits-1)-1
        emin = -emax+1
        yield Bitallocation(
            num_total_bits,
            num_exponent_bits,
            num_significand_bits,
            emax,
            emin,
        )

for bitallocation in iter_bit_allocations(8):
    nsb = bitallocation.num_significand_bits
    neb = bitallocation.num_exponent_bits
    ntb = bitallocation.num_total_bits
    emax = bitallocation.emax
    emin = bitallocation.emin
    ctx = gmpy2.context()
    with gmpy2.local_context(ctx, precision=nsb, emin=emin, emax=emax) as ctx: 
        Ys = [mpfr(x) for x in xs]
        ys = [float(y) for y in Ys]
        print(f"ntb = {ntb}, nsb = {nsb}, neb = {neb}, emin = {emin}, emax = {emax}")
        MAX_EXPONENT = 2**(neb-1)-1
        MAX_MANTISSA = 2**(nsb-1)-1
        MAX_PRECISION_MANTISSA_RATIO = (MAX_MANTISSA/(2**(nsb-1)))
        MAX_FLOAT = MAX_PRECISION_MANTISSA_RATIO * 2**(MAX_EXPONENT)
 
        MPFR_MAX_FLOAT = mpfr(MAX_FLOAT)
        try:
            MAX_FLOAT_PLUSONE = MAX_FLOAT/MAX_PRECISION_MANTISSA_RATIO
        except ZeroDivisionError:
            MAX_FLOAT_PLUSONE = float('inf')
        MPFR_MAX_FLOAT_PLUSONE = mpfr(MAX_FLOAT_PLUSONE)

        #print(MPFR_MAX_FLOAT, MPFR_MAX_FLOAT_PLUSONE, MAX_FLOAT_PLUSONE)
        plt.plot(xs, ys, label = f"sb = {nsb}, eb = {neb}, tot = {ntb}")

plt.legend()
plt.show()
