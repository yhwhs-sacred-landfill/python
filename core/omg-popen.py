#!/usr/bin/python3

import os

# popen, pclose: pipe stream to or from a process
# signature:     popen(cmd, mode='r', buffering=-1)
x = os.popen('cowsay boop').read()
print(x)

x = os.popen('echo abcdefg', 'r')
x.read(1)
x.read(1)
x.read(1)

x = os.popen('cowsay', 'w')
x.write('hey')
x.write(' there ')
x.write('babycakes')
x.close()


# Regular pipes: just a refresher
# Typically defined before and used after a fork()
r,w = os.pipe()
os.write(w, b'hey baby')
os.read(r, 1)           # Returns b'h'
os.read(r, 10)          # Returns b'ey baby'
