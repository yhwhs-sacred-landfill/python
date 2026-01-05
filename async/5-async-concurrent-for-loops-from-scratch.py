#!/usr/bin/env python3

"""
    Concurrently execute async functions
    and await statements with no asyncio.
"""

import time
from collections import deque


async def arange1(start, stop=None, step=1):
    if stop is None:
        stop = start
        start = 0
    current = start
    while current < stop:
        await scheduler()
        yield current
        current += step


class arange2:

    def __init__(self, start, stop=None, step=1):
        if stop is None:
            stop = start
            start = 0
        self.start = start
        self.stop = stop
        self.step = step

    async def __aiter__(self):
        current = self.start
        while current < self.stop:
            await scheduler()
            yield current
            current += self.step


async def foo():
    print(f"foo: entering foo")
    async for n in arange1(10):
        print(f"foo: n is {n}")
        value = await scheduler()
        print(f"foo: await schedule returned {value}")
    return 42


async def bar():
    print(f"bar: entering bar")
    async for n in arange2(10):
        print(f"bar: n is {n}")
        value = await scheduler()
        print(f"bar: await schedule returned {value}")
    return 69


class scheduler:

    def __await__(self):
        return (yield self)


class kernel:

    _current = None

    @classmethod
    def current(cls):
        return cls._current

    @classmethod
    def current_name(cls):
        return getattr(cls._current, '__name__', None)

    @classmethod
    def run(cls, *tasks):
        tasks = deque(tasks)
        results = []
        yieldeds = []
        while True:
            if not tasks:
                break
            cls._current = coro = tasks.popleft()
            try:
                if coro.cr_await is None:
                    yielded = coro.send(None)
                else:
                    yielded = coro.send('magic')
                yieldeds.append(yielded)
            except StopIteration as exc:
                results.append(exc.value)
            else:
                tasks.append(coro)
        return (results, yieldeds)

results, yieldeds = kernel.run(foo(), bar())

