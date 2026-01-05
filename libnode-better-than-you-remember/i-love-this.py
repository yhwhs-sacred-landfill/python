#!/usr/bin/python3

# A few of my favorite idioms ever, built from 
# python primitives and stuff from jlib I wrote.

from jlib import listy, linked, upgrade, upgradeitems, upgradeall

letters = ['a','b','c','d','e']

for i, (l, r) in enumerate(listy(letters).pairs):
    print(i,l,r)

print()

for x in linked(listy(map(upgrade, letters))).inner:
    print(x.left, x, x.right)

print()

for x in linked(upgradeitems(letters)):
    print(x.left, x, x.right)

print()

for x in linked(upgradeitems(letters), Null = '!'):
    print(x.left, x, x.right)

print()

for x in upgradeall(letters).inner:
    print(x.left, x, x.right)

print()

for (l,r) in upgradeall(letters, Null = 'X').pairs:
    print("%s <- (%s, %s) -> %s" % (l.left, l, r, r.right))
