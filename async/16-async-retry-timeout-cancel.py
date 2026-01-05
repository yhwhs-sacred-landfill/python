#!/usr/bin/env python3

import os
import sys
import time
import random
import inspect
import asyncio

async def hang():
    await asyncio.sleep(100000)

async def fail():
    await asyncio.sleep(0.1)
    1/0

async def work():
    await asyncio.sleep(random.random())

async def maybe_hang():
    if coinflip():
        await hang()

async def maybe_fail():
    if coinflip():
        await fail()

def coinflip(p=0.5):
    return random.uniform(0, 1) < p


async def job(n):
    if n % 10 == 1:
        # some tasks hang forever
        await hang()
    elif n % 10 == 2:
        # some tasks raise an exception
        await fail()
    elif n % 10 == 3:
        # some tasks may hang forever, but may succeed if retried
        await maybe_hang()
    elif n % 10 == 4:
        # some tasks raise an exception, but may succeed if retried
        await maybe_fail()
    else:
        # some tasks do some work and return
        await work()
    return n


class Task(asyncio.Task):

    def __init__(self, func, *args, **kwds):
        loop = asyncio.get_event_loop()
        coro = func(*args, **kwds)
        super().__init__(coro, loop=loop)
        self._spec = (func, args, kwds)
        self._attempt = 1
        self._max_attempts = 1
        self._born = time.time()
        self._started = time.time()

    def func(self):
        func, args, kwds = self._spec
        return func

    def retry(self):
        func, args, kwds = self._spec
        task = self.__class__(func, *args, **kwds)
        task._attempt = self._attempt + 1
        task.set_name(self.get_name())
        task._born = self._born
        return task

    def exhausted(self):
        return self._attempt > self._max_attempts

    def max_attempts(self):
        return self._max_attempts

    def set_max_attempts(self, n):
        self._max_attempts = n
        return self

    def age(self):
        return time.time() - self._born

    def uptime(self):
        return time.time() - self._started


async def main():

    tasks = []
    max_attempts = 3
    for n in range(100):
        task = Task(job, n)
        task.set_name(f"Task-{n:02d}")
        task.set_max_attempts(max_attempts)
        tasks.append(task)

    results = {}
    exceptions = {}
    stalled = {}
    timeout = 1

    while tasks:
        done, tasks = await asyncio.wait(
            tasks,
            timeout=timeout,
            return_when=asyncio.ALL_COMPLETED,
        )
        tasks = list(tasks)
        print(f'done: {len(done)}, remaining: {len(tasks)}')
        for n, task in enumerate(done):
            name = task.get_name()
            try:
                result = await task
            except BaseException as exc:
                print(f"Got exception {exc} from task {name}")
                exceptions[name] = exc
                if not task.exhausted():
                    tasks.append(task.retry())
            else:
                results[name] = result
                print(f"Got result {result} from task {name}")

        if not done:
            print(f"Retrying {len(tasks)} hung tasks.")
            for n, task in enumerate(tasks):
                print(f"Cancelling hung task: {task.get_name()}")
                task.cancel()
                if not task.exhausted():
                    print(f"Rescheduled hung task: {task.get_name()}")
                    tasks[n] = task.retry()
                else:
                    print(f"Giving up on task: {task.get_name()}")
                    stalled[task.get_name()] = task

    return results, exceptions, stalled

results, exceptions, stalled = asyncio.run(main())
