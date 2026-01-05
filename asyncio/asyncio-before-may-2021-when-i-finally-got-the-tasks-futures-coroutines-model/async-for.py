#!/usr/bin/python3

import time
import asyncio

async def coro(n):
    # print(f"coro: {n} -> {n**2}")
    return n**2

def func(n):
    # print(f"func: {n} -> {n**2}")
    return n**2

class arange:

    def __init__(self, n):
        self._range = iter(range(n))

    async def __anext__(self):
        try:
            n = next(self._range)
            # print(f"anext: {n}")
            return n
        except StopIteration:
            # print(f"anext: finished")
            raise StopAsyncIteration

    def __aiter__(self):
        return self


async def main():

    N = 1_000_000

    before = time.time()
    func_sync_for  = [func(n) for n in range(N)]
    after = time.time()
    total = after - before
    print(f"Computing 'func_sync_for' took: {total}")

    before = time.time()
    coro_sync_for = [await coro(n) for n in range(N)]
    after = time.time()
    total = after - before
    print(f"Computing 'coro_sync_for' took: {total}")

    before = time.time()
    func_async_for  = [func(n) async for n in arange(N)]
    after = time.time()
    total = after - before
    print(f"Computing 'func_async_for' took: {total}")

    before = time.time()
    coro_async_for = [await coro(n) async for n in arange(N)]
    after = time.time()
    total = after - before
    print(f"Computing 'coro_async_for' took: {total}")

    print(func_sync_for[0:5])
    print(coro_sync_for[0:5])
    print(func_async_for[0:5])
    print(coro_async_for[0:5])

    return


loop = asyncio.new_event_loop()
loop.run_until_complete(main())
loop.close()
