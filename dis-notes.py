#!/usr/bin/python3

import dis

def boop(x):
    n = 42
    m = 69
    o = 666
    p = m
    return x

dis.dis(boop)

dis.disassemble(boop.__code__)

dis.show_code(boop.__code__)
