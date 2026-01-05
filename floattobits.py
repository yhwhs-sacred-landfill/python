#!/usr/bin/env python3

import struct

def float32tobits(x):
    s = struct.pack('>f', x)
    [b] = struct.unpack('>l', s)
    return bin(b)

def float64tobits(x):
    s = struct.pack('>d', x)
    [b] = struct.unpack('>q', s)
    return bin(b)

