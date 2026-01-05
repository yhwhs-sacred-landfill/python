#!/usr/bin/python3

# Must be run as root
import re

f = open('/dev/mem', 'br+')

# To read a single byte
f.read(1)

# To read until the next line continuation character
f.readline()

# To get a list of the next 100 characters
list(map(hex, list(f.read(100))))

# To get a list of the next 100 characters, in 0xff hex format
list(map(hex, list(f.read(100))))

# To get a list of the next 100 characters, in "ascii if possible" format
l = [f.read(1) for i in range(100)]

def strings(n):
    l = []
    import string
    for i in range(n):
        try: l.append(f.read(1).decode('utf-8'))
        except: pass

    return ''.join([c for c in l if c in string.printable])

def grepchunk(regex, chunksize = 10000):
    i = 0
    while i < 1000:
        s    = strings(chunksize)
        hits = re.findall(regex, s)
        if len(hits) > 0: break
        i += 1
    return hits

grepchunk('.*[Mm]emory.*')

