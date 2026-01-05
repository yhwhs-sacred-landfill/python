#!/usr/bin/env python3

import sys
import math
import random
import numpy as np
import matplotlib.pyplot as plt
from operator import add
from operator import mul
from functools import reduce
from collections import Counter

bedfords = []

N = 6969

for k in range(1_000_000):
    # n = math.exp(random.randint(0, 100))
    n = reduce(mul, [random.randint(0, N) for _ in range(3)])
    # n = random.randint(0, 2**32)
    # m = random.randint(0, 2**32)
    # n = eval('0x'+open('/dev/urandom', 'rb').read(4).hex()) 
    s = str(n)
    bedfords.append(int(s[0]))
    if k % 1000 == 0:
        print(k)

#bedfords = [int(f'{x}'[0]) for x in np.arange(1, 2**8)]
counts = Counter(bedfords)
items = sorted(counts.items())
keys = [x[0] for x in items]
vals = [x[1] for x in items]
plt.bar(keys, vals)
plt.show()

#plt.hist(bedfords)
#plt.show()
