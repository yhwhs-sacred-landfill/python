#!/usr/bin/env python3

class C:
    __class_getitem__ = classmethod(lambda cls, item: 'world')

assert C['hello'] == 'world'

