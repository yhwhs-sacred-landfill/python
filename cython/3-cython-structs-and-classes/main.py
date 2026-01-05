#!/usr/bin/env python3

import pyximport
pyximport.install(language_level=2)

import mod

print(b1 := mod.bunny(b'Jason', 33))
print(b2 := mod.bunny(b'Mei', 25))

print(b1.describe())
print(b2.describe())

import random
for n in range(10):
    mod.spam(n, random.choice(['Spam', 'Hell', 'Salad']).encode())

mod.print_sizeof_spam()
