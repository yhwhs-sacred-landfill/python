#!/usr/bin/env python3

import random
import asyncio

async def do_the_dishes(name):
    num_dishes = 20
    time_per_dish = lambda: random.uniform(0.1, 0.3)
    for n in range(num_dishes):
        await asyncio.sleep(time_per_dish())
        print(f"do_the_dishes({name}): Cleaned dish {n}")
    return name


async def take_out_trash(name):
    num_trashcans = 5
    time_between_trashcans = lambda: 1 + random.uniform(-0.5, +0.5)
    time_between_house_and_dumpster = lambda: 3 + random.uniform(-0.5, +0.5)
    for n in range(num_trashcans):
        await asyncio.sleep(time_between_trashcans())
        print(f"take_out_trash({name}): Emptied trashcan {n}")
    await asyncio.sleep(time_between_house_and_dumpster())
    return name


async def assign_jobs():
    worker_names = ('Shmoopy', 'Boopy')
    worker_names = sorted(worker_names, key=lambda x: random.random())
    worker_jobs = (take_out_trash, do_the_dishes)
    coros = [coro(name) for coro, name in zip(worker_jobs, worker_names)]
    return coros


async def coroutines_to_tasks(coros):
    return [asyncio.create_task(coro) for coro in coros]


async def main_1a_awaiting_coroutines_runs_them_sequentially():
    coros = await assign_jobs()
    for coro in coros:
        name = await coro


async def main_1b_awaiting_tasks_runs_them_concurrently():
    coros = await assign_jobs()
    tasks = await coroutines_to_tasks(coros)
    for task in tasks:
        name = await task


async def main_2a_running_coroutines_with_gather_runs_them_concurrently():
    coros = await assign_jobs()
    await asyncio.gather(*coros)


async def main_2b_running_tasks_with_gather_runs_them_concurrently():
    coros = await assign_jobs()
    tasks = await coroutines_to_tasks(coros)
    await asyncio.gather(*tasks)


async def main_3a_running_tasks_with_wait_runs_them_concurrently():
    coros = await assign_jobs() # asyncio.wait requires tasks
    pending = await coroutines_to_tasks(coros)
    while pending:
        done, pending = await asyncio.wait(pending, return_when=asyncio.FIRST_COMPLETED)
        assert len(done) == 1
        [task] = done
        task_name = task.get_name()
        coro_name = task.get_coro().__name__
        result = task.result()
        print(f"finished task: {task_name} {coro_name} with result {result}")


#asyncio.run(main_1a_awaiting_coroutines_runs_them_sequentially())
asyncio.run(main_1b_awaiting_tasks_runs_them_concurrently())
#asyncio.run(main_2a_running_coroutines_with_gather_runs_them_concurrently())
#asyncio.run(main_2b_running_tasks_with_gather_runs_them_concurrently())
#asyncio.run(main_3a_running_tasks_with_wait_runs_them_concurrently())
