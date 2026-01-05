#!/usr/bin/python3

# Note: namedtuples are essentially tuples, so they're immutable.
# So we can read john.name, but we can't set john.name = 'boop'

from collections import namedtuple

Person = namedtuple('Person', 'name age sex')
john = Person(name='john', age=30, sex='male')
jane = Person(name='jane', age=29, sex='female')
ps = [john, jane]

[print("%s is a %s year old %s" % (p.name, p.age, p.sex)) for p in ps]

