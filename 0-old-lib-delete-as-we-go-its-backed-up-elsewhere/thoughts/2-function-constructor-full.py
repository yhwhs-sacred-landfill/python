#!/usr/bin/env python3

function = type(lambda x: x)

def bar(n):
    print(f'z = {z}')
    for k in range(n):
        print(f"{k}: zomg bar")

def mkfunc(y):
    x = 42+y
    def state():
        nonlocal x
        x += 1
        print(f"state: x={x}")
        return x
    return state

state = mkfunc(100)
cell = state.__closure__[0]
#Cell = type(cell)
#cell = Cell(69)

code = state.__code__
namespace = {'z': 42} | __builtins__.__dict__
func = function(
    code, namespace, name='lol', argdefs=(8,), closure=(cell,)
)
func()

