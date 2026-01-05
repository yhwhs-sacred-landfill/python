#!/usr/local/bin/python3.8

from itertools import count
g = (x**2 for x in count())

while (x := next(g)) < 100:
    print(x)

print('=====================')

fp = open('/etc/hosts')
while (line := fp.readline()):
    print(line.strip()) if '192' in line else None

