#!/usr/bin/env python3

"""
    There's nothing inherently "concurrent" or "asynchronous" about
    async functions. The thing that allows them to execute concurrently
    is when they await some object whose __await__ method has a yield
    in it.
"""

async def foo(x):
    print(f"foo: saw 0 awaits")
    a = await bar(x-1)
    print(f"foo: saw 1 awaits")
    b = await bar(x)
    print(f"foo: saw 2 awaits")
    c = await bar(x+1)
    print(f"foo: saw 3 awaits")
    return (a, b, c)

async def bar(x):
    return await async_value(x**2)

class async_value:

    # suppose we called this class "future"

    def __init__(self, value):
        self.value = value

    def __await__(self):
        yield self
        return self.value

def run(coro):
    coro_wrapper = coro.__await__()
    n = 1
    while True:
        print(f"loop {n}")
        try:
            # one send no longer runs the entire thing!
            coro_wrapper.send(None)
        except StopIteration as e:
            value = e.value
            break
        n += 1
    return value

run(foo(4))

