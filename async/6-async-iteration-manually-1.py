#!/usr/bin/env python3

async def arange(start, stop=None, step=1):
    if stop is None:
        stop = start
        start = 0
    current = start
    while current < stop:
        yield current
        current += step

# how to run async iteration manually, outside of an async function.
ar = arange(10)
ai = ar.__aiter__()
assert ar == ai

while True:
    try:
        aa = ai.__anext__()
        aw = aa.__await__()
        print(aw.send(None))
    except StopIteration as e:
        print(e.value)
    except StopAsyncIteration as e:
        break

