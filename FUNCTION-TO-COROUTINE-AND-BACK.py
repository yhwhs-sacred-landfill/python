#!/usr/bin/env python3

async def foo():
    return 42

async def g():
    return await foo()

def f():
    return 42

def function_to_coroutine(func):
    co = func.__code__
    func.__code__ = co.replace(co_flags=co.co_flags | 0x180)
    return func

def coroutine_to_function(coro):
    co = coro.__code__
    coro.__code__ = co.replace(co_flags=co.co_flags & ~0x180)
    return coro

function_to_coroutine(f)
coroutine_to_function(g)

print('g is now a function:', g())

import asyncio
print('f is now a coroutine: ', end='')
print(asyncio.run(f()))
