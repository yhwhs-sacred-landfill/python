#!/usr/bin/python3

import asyncio

class ticker:

    """Yield numbers from 0 to *to* every *delay* seconds."""
    def __init__(self, label, delay, finish = 100):
        print("Entering ticker.__init__")
        self.label = label
        self.delay = delay
        self.i = 0
        self.finish = finish

    def __aiter__(self):
        print(f"Entering __aiter__ with delay {self.delay}")
        return self

    async def __anext__(self):
        print(f"{self.label}: Entering __anext__ round i = {self.i:03d}")
        if self.i < self.finish:
            self.i += 1
            await asyncio.sleep(self.delay)
            return self.i
        else:
            raise StopAsyncIteration

async def coro(label, time = 0.01, max = 100):
    print(f"Entering coro with time value {time}")
    aiter = ticker(label, time, max)
    result = [i**2 async for i in aiter]
    return result

loop = asyncio.get_event_loop()

awaitables = [coro(f'{i:03d}', 0.01 * i) for i in range(10, 15)]
#future = asyncio.ensure_future()
future = asyncio.gather(*awaitables)
loop.run_until_complete(future)

result = future.result()
print(result)
