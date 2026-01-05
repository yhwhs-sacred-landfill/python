#!/usr/bin/python3

def run_coroutine(g):
    try:
        g.send(None)
    except StopIteration as e:
        return e.args[0]

async def slow_fib(n):
    if n in (0, 1):
        result = n
    else:
        result = await slow_fib(n-1) + await slow_fib(n-2)
    return result

g = slow_fib(35)
result = run_coroutine(g)
print(result)
