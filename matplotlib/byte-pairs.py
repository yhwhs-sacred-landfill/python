#!/usr/bin/python3.6

# Note: this was fun to play with,
# but the current version seems to
# hang matplotlib even if we just read
# part of the hd.img file which we made
# from copying gigabyte blocks of /dev/sda
# using dd.

import os, sys
import numpy as np
import scipy as sp
from matplotlib import pyplot as plt

bytecounts = np.zeros((256*256, 3), dtype = np.uint64)

row = 0
for byte1 in range(0x00, 0x100):
    for byte2 in range(0x00, 0x100):
        bytecounts[row, 0] = byte1
        bytecounts[row, 1] = byte2
        row += 1

hd = open('hd.img', 'rb').read()

byte2 = hd[0]
for i in range(len(hd) - 1):
    byte1 = byte2
    byte2 = hd[i+1]
    row   = (256 * byte1) + (byte2)
    bytecounts[row, 2] += 1
    if (i % 1024**2 == 0): print(i)
    i += 1

#xs = {(row[0], row[1]) : row[2] for row in bytecounts}
#xs = np.array(sorted(xs.items()))
xs = bytecounts[1:, 2]
plt.xlabel('Bytes')
plt.ylabel('Frequency')
plt.title('Frequency of bytes on disk.')
plt.bar(
    range(len(xs)),
    xs
)
plt.show()
