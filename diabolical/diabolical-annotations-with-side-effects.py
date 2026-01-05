#!/usr/bin/python3

def ohgod():
    def f(x): return 'hello'
    globals()['f'] = f

def f(x):
    def g() -> ohgod(): pass
    return x

print(f(2))
print(f(2))
