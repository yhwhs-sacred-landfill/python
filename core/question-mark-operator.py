#!/usr/bin/python3

# Python has a form of the (A) ? (B) : (C) operator
# from many other languages, but it's written in
# the opposite order, like this:
#
# x if Predicate else y
#
# For instance
print('beep' if True else 'boop')
print('beep' if False else 'boop')

# We can use the same magic inside list comprehensions
# even along with the filtering we're already allowed to do
# in list comprehensions *after* the for statement
print([x**2 if x%2==1 else x**3 for x in range(10)])
print([x**2 if x%2==1 else x**3 for x in range(10) if x not in (4,7)])
