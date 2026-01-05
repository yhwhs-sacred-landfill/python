#!/usr/bin/env python3

def TRUE(x):
    return lambda y: x

def FALSE(x):
    return lambda y: y

def NOT(x):
    return x(FALSE)(TRUE)

assert NOT(FALSE) is TRUE
assert NOT(TRUE) is FALSE

def AND(x):
    return lambda y: x(y)(x)

assert AND(TRUE)(TRUE) is TRUE
assert AND(TRUE)(FALSE) is FALSE
assert AND(FALSE)(TRUE) is FALSE
assert AND(FALSE)(FALSE) is FALSE

def OR(x):
    return lambda y: x(x)(y)

assert OR(TRUE)(TRUE) is TRUE
assert OR(TRUE)(FALSE) is TRUE
assert OR(FALSE)(TRUE) is TRUE
assert OR(FALSE)(FALSE) is FALSE

def XOR(x):
    return lambda y: OR(AND(x)(NOT(y)))(AND(NOT(x))(y))

assert XOR(TRUE)(TRUE) is FALSE
assert XOR(TRUE)(FALSE) is TRUE
assert XOR(FALSE)(TRUE) is TRUE
assert XOR(FALSE)(FALSE) is FALSE

def NAND(x):
    return lambda y: NOT(AND(x)(y))

assert NAND(TRUE)(TRUE) is FALSE
assert NAND(TRUE)(FALSE) is TRUE
assert NAND(FALSE)(TRUE) is TRUE
assert NAND(FALSE)(FALSE) is TRUE

