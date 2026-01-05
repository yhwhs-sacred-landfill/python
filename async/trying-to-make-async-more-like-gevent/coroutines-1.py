#!/usr/bin/env python3

import inspect
import threading
import functools

### contexts

class async_context:
    def __enter__(self):
        _local.coroutine_level += 1
        return self
    def __exit__(self, et, rv, tb):
        _local.coroutine_level -= 1
        return

class sync_context:
    def __enter__(self):
        self._saved = _local.coroutine_level
        _local.coroutine_level = 0
        return self
    def __exit__(self, et, rv, tb):
        _local.coroutine_level = self._saved
        return

### runners

class runner:

    _module = NotImplemented

    @property
    def name(self):
        return self.__class__.__name__

    def run(self, coro):
        with async_context():
            return self._module.run(coro)

    async def sleep(self, n):
        return await self._module.sleep(n)

import asyncio

class asyncio_runner(runner):

    _module = asyncio

    def spawn(self, func, *args, **kwds):
        with async_context():
            return func(*args, **kwds)

    async def gather(self, *coros):
        return await asyncio.gather(*coros)

import curio

class curio_runner(runner):

    _module = curio

    def spawn(self, func, *args, **kwds):
        with async_context():
            task = curio.spawn(func, *args, **kwds)
            return task

    async def gather(self, *coros):
        tasks = [await task for task in coros]
        async with curio.TaskGroup(tasks) as g:
            await g.join()
            return g.results

import gevent

class gevent_runner(runner):

    def run(self, coro):
        with async_context():
            return self._run_coroutine(coro)

    def spawn(self, func, *args, **kwds):
        #with async_context():
            func = coroutine(func).func
            return gevent.spawn(lambda: func(*args, **kwds))

    async def gather(self, *coros):
        #with async_context():
            gevent.joinall(coros)
            return [self._run_coroutine(g.get()) for g in coros]

    async def sleep(self, n):
        return gevent.sleep(n)

    def _run_coroutine(self, coro):
        aw = coro
        while True:
            try:
                v = aw.send(None)
            except StopIteration as exc:
                return exc.value
            except Exception as exc:
                raise exc

### the run interface

def get_coroutine_runner():
    return _local.coroutine_runner

def set_coroutine_runner(runner):
    _local.coroutine_runner = runner()

def run(coro):
    ctx = get_coroutine_runner()
    return ctx.run(coro)

def spawn(func, *args, **kwds):
    ctx = get_coroutine_runner()
    return ctx.spawn(func, *args, **kwds)


_local = threading.local()
_local.coroutine_level = 0
_local.coroutine_runner = curio_runner()


### coroutine

def coroutine(func):
    if hasattr(func, '_is_coroutine'):
        return func
    if not inspect.iscoroutinefunction(func):
        raise TypeError(type(func))
    @functools.wraps(func)
    def meta(*args, **kwds):
        coro = func(*args, **kwds)
        if _local.coroutine_level > 0:
            return coro
        else:
            return run(coro)
    meta._is_coroutine = True
    meta.func = func
    return meta


@coroutine
async def gather(*coros):
    ctx = get_coroutine_runner()
    return await ctx.gather(*coros)

@coroutine
async def sleep(t):
    ctx = get_coroutine_runner()
    return await ctx.sleep(t)


### examples

@coroutine
async def sleepy(n):
    print(f"sleepy {n} entering")
    await sleep(n)
    print(f"sleepy {n} exiting")

@coroutine
async def foo(n):
    print(f"foo {n} entering")
    result = await bar(n)
    print(f"foo {n} exiting")
    return result

@coroutine
async def bar(n):
    print(f"bar {n} entering")
    result = n**2
    await sleep(n)
    print(f"bar {n} exiting")
    return result

@coroutine
async def baz(n):
    print(f"baz {n} entering")
    await sleep(n)
    print(f"baz {n} exiting")
    return n**2

def banner(msg, char='#'):
    lines = (
        char*(len(msg) + 8) + '\n',
        char*3 + f" {msg} " + char*3 + '\n',
        char*(len(msg) + 8),
    )
    print(''.join(lines))

def main():
    ctx_name = get_coroutine_runner().name

    banner(f"Demonstration of {ctx_name}")
    print(f"### 1. Running coroutines in sync context")

    a = foo(0)
    b = bar(0)
    c = baz(0)
    results = [a, b, c]

    print(f"### 2. Running coroutines in async context")
    coros = [spawn(foo, 2), spawn(bar, 2), spawn(baz, 2)]
    results += gather(*coros)

    return results

rs = []
for runner in (asyncio_runner, curio_runner, gevent_runner):
    set_coroutine_runner(runner)
    r = main()
    rs.append(r)

print(rs)

