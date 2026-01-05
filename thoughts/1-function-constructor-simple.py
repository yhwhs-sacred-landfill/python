#!/usr/bin/env python3

function = type(lambda x: x)

def bar(n=5):
    for k in range(n):
        print(f"{k}: zomg bar")


code = bar.__code__
func = function(code, globals(), name='lol', argdefs=(10,))
func()
