#!/usr/bin/env python3

def bar(x):
    print(f"running bar")
    return foo(x)

def foo(x):
    print(f"running foo")
    return x**2
