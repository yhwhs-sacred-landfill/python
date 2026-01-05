#!/usr/bin/env python3

__all__ = [
    'pl',
    'pload',
    'pdump',
]

import pickle

def pl(filename):
    return pickle.load(open(filename, 'rb'))

def pload(filename):
    return pickle.load(open(filename, 'rb'))

def pdump(object, filename):
    return pickle.dump(object, open(filename, 'wb'))

