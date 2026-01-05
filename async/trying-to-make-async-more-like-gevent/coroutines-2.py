#!/usr/bin/env python3

import asyncio
import inspect
import threading
import functools

### contexts

class AsyncioBackend:
    def run(self, coro):
        return asyncio.run(coro)

class coroutine:
    def __init__(self, corofunc):
        self.corofunc = corofunc
        self.backend = AsyncioBackend()
        self.context = 'sync'

    def function(self, *args, **kwds):
        coro = self.corofunc(*args, **kwds)
        return self.run(coro)

    def run(self, coro):
        return self.backend.run(coro)

    def __call__(self, *args, **kwds):
        ctx = get_context()
        if ctx == 'sync':
            return self.function(*args, **kwds)
        elif ctx == 'async':
            return self.corofunc(*args, **kwds)
        else:
            raise ValueError(self.context)

@coroutine
async def foo(n):
    return await bar(n)

@coroutine
async def bar(n):
    return n**2

print(foo(3))
