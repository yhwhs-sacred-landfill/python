#!/usr/bin/python3

from math import log10, floor

n       = 0xffff
digits  = 1+floor(log10(n)/log10(16))

f = open('unicode', 'w')
for i in range(n+1):
    s = "%s:  %s\n" % ('0x'+str(hex(i)[2:]).zfill(digits), chr(i))
    try:
        f.write(s)
    except UnicodeEncodeError:
        pass
    # print(s[:-1])

f.close()


