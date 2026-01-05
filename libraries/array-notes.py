#!/usr/bin/python3

# array: Like lists, but the types are more constrained
import array
a = array.array('l')    # must be b, B, u, h, H, i, I, l, L, q, Q, f or d
a.extend([1,2,3])       # a == array('l', [1, 2, 3])
a.extend(['x'])         # TypeError: an integer is required (got type str)

a = array.array('u')
a.extend(['x','y','z']) # a == array('u', 'xyz')
a.extend([1,2,3])       # TypeError: array item must be unicode character

a = array.array('b')
a.extend([1,2,3])       # a == array('b', [1, 2, 3])
a.extend(b"abc")        # a == array('b', [1, 2, 3, 97, 98, 99])

