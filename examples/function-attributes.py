#!/usr/bin/python3

def funky(a, b, c='cake', d='dicks', *, x='sex', y='yomama'):
    print(dir(funky))
    print()
    print(dir())
    print(funky.__defaults__)
    print(funky.__kwdefaults__)
    print(funky.__qualname__)
    print(funky.__name__)

funky(1,2,3)
