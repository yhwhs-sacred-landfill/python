#!/usr/bin/env python2

# Notes from http://docs.python.org/2/library/itertools.html

# See http://docs.python.org/2/library/itertools.html#recipes
# for awesome minimal examples of how to use these functions to do
# really cool things very quickly

import itertools

def getSome(iterator, n):
    for i in range(n):
        try:
            print iterator.next()
        except StopIteration:
            break

# INFINITE ITERATORS

# count
iterator = itertools.count(start=8, step=3)
getSome(iterator, 10)

# cycle
iterator = itertools.cycle('ABCD')
getSome(iterator, 10)

# repeat
iterator = itertools.repeat('abc')
getSome(iterator, 10)


# ITERATORS TERMINATING ON SHORTEST INPUT

# chain
iterator = itertools.chain('abcdef', 'ghijklmnop')
getSome(iterator, 10)

it,fil = itertools,filter
c = it.chain(fil(lambda x: x % 2, range(20)),
             map(lambda x: x**2,  range(10)), 
             it.count())
[next(c) for i in range(40)]

# compress
iterator = itertools.compress('abcdefgh', [1,0,1,1,0,1,0])
getSome(iterator, 10)

# dropwhile
iterator = itertools.dropwhile(lambda x: x<5, [1,2,4,6,4,2,1])
getSome(iterator, 10)

# groupby (weird)
iterator = itertools.groupby(sorted([1,2,1,1,3,4,2,3,5]))
getSome(iterator, 10)

l = itertools.groupby(sorted([1,2,1,1,3,4,2,3,5]), lambda x: x % 2)
print([(x[0], list(x[1])) for x in l])

l = itertools.groupby([1,2,1,1,3,4,2,3,5], lambda x: x % 2)
print([(x[0], list(x[1])) for x in l])

# ifilter
iterator = itertools.ifilter(lambda x: x%2, range(10))
getSome(iterator, 10)

# ifilterfalse
iterator = itertools.ifilterfalse(lambda x: x%2, range(10))
getSome(iterator, 10)

# islice
iterator = itertools.islice('ABCDEFG', 0, 10, 2)
getSome(iterator, 10)

# imap
iterator = itertools.imap(pow, (2,3,10), (5,2,3))
getSome(iterator, 10)

# starmap
iterator = itertools.starmap(pow, [(2,5), (3,2), (10,3)])
getSome(iterator, 10)

# tee
iterator = itertools.chain('abcdef', 'ghijklmnop')
spliterator = itertools.tee(iterator, 3)
spliterator[0].next()
spliterator[0].next()
spliterator[0].next()
spliterator[1].next()
spliterator[1].next()
spliterator[1].next()
spliterator[2].next()
spliterator[2].next()
spliterator[2].next()

# takewhile
iterator = itertools.takewhile(lambda x: x<5, [1,2,4,6,4,2,1])
getSome(iterator, 10)

# izip
iterator = itertools.izip('ABCD', 'xy')
getSome(iterator, 10)

# izip_longest
iterator = itertools.izip_longest('ABCD', 'xy', fillvalue='-')
getSome(iterator, 10)

# COMBINATORIAL GENERATORS

# product (cartesian)
iterator = itertools.product([1,2,3],['a','b','c'])
getSome(iterator, 10)

# permutations
iterator = itertools.permutations(range(3), 2)
getSome(iterator, 50)
iterator = itertools.permutations(range(3))
getSome(iterator, 50)

# combinations
iterator = itertools.combinations(range(3), 2)
getSome(iterator, 50)

# combinations_with_replacement
iterator = itertools.combinations_with_replacement(range(3), 2)
getSome(iterator, 50)

