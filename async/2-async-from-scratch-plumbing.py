#!/usr/bin/env python3

"""
    There's nothing inherently "concurrent" or "asynchronous" about
    async functions. The thing that allows them to execute concurrently
    is when they await some object whose __await__ method has a yield
    in it.
"""

async def foo(x):
    a = await bar(x-1)
    b = await bar(x)
    c = await bar(x+1)
    return (a, b, c)

async def bar(x):
    return x**2

def run(coro):
    coro_wrapper = coro.__await__()
    n = 1
    while True:
        print(f"loop {n}")
        try:
            # one send runs the entire thing,
            # including all three awaits in foo,
            # because none of the awaited objects
            # have an await method with a yield in it.
            coro_wrapper.send(None)
        except StopIteration as e:
            value = e.value
            break
        n += 1
    return value

run(foo(4))

