#!/usr/bin/python3

import os, sys, re, glob

class Singleton:
    obj = type('Cake', (), dict(yo='mama',so='fat'))
    def __new__(cls,name='',bases=(),dict={}):
        return cls.obj

c = Singleton()
print(c.__dict__)
print(Singleton() == Singleton())
