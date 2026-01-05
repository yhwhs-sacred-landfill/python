#!/usr/bin/env python3

import time
import random
import asyncio

async def waiter(event):
    n = 0
    self = asyncio.current_task()
    name = self.get_name()
    loop = asyncio.get_event_loop()
    while n < 5:
        await event.wait()
        n += 1
        event.clear()
        print(f'{name}: got event number {n}')
        loop.call_soon(lambda: event.set())
        await asyncio.sleep(random.random())
    return self

async def main():
    num_workers = 5

    # Create an Event object.
    event = asyncio.Event()

    # Spawn a Task to wait until 'event' is set.
    waiter_tasks = [asyncio.create_task(waiter(event)) for n in range(num_workers)]

    # Sleep for 1 second and set the event.
    await asyncio.sleep(0)
    event.set()

    # Wait until the waiter task is finished.
    tasks = await asyncio.gather(*waiter_tasks)
    print(f"All tasks finished.")
    for task in tasks:
        print(task)

asyncio.run(main())

