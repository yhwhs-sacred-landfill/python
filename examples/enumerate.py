#!/usr/bin/python3

# Never type "for i in range(len(thing))"
# Do this instead

import string

for i,l in enumerate(string.ascii_lowercase):
    print('item({0:02d}) == "{1}"'.format(i, l))
