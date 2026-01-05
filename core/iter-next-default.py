#!/usr/bin/python3

# Note: We can get around that obnoxious StopIteration business by
# calling next() with two arguments. The signature of next is:
# next(iterator[, default])
# From help(next)
# "If default is given and the iterator is exhausted, it is returned 
#  instead of raising StopIteration."

# So we can do weird stuff like:
sentinel = object()
iterator = (x**2 for x in range(11))
while True:
    elem = next(iterator, sentinel)
    if elem is sentinel: break
    print("Reached %s" % elem)
