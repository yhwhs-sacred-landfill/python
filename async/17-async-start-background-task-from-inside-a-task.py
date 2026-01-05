#!/usr/bin/env python3

import os
import sys
import logging
import asyncio

import nest_asyncio
nest_asyncio.apply()

import slang
logger = slang.getlogger(__name__)


def embed():
    import IPython
    IPython.embed()

def breakpoint():
    import sys
    import pdb
    import rlcompleter
    frame = sys._getframe(1)
    namespace = {**frame.f_globals, **frame.f_locals}
    pdb.Pdb.complete = rlcompleter.Completer(namespace).complete
    pdb.Pdb().set_trace(frame)

async def background(n):
    logger.info(f"Starting background jorb! {n}")
    await asyncio.sleep(n)
    secret = n**2
    logger.info(f"Finished background jorb! secret is {secret}")
    return secret

async def download(n):
    await asyncio.sleep(1)
    return {'df': n}

def done(task):
    print(f"task done! {task}")

async def job(n):
    logger.info(f"Beginning job {n}")
    df = await download(n)
    logger.info(f"Got df, compressing in background.")
    job = background(n)
    task = asyncio.create_task(job)
    task.add_done_callback(done)
    return df

async def main():
    coros = [job(n) for n in range(10)]
    dfs = await asyncio.gather(*coros)

    try:
        await asyncio.wait(asyncio.all_tasks(), timeout=7)
    except Exception as exc:
        print(f"{exc}")

    for task in asyncio.all_tasks():
        logger.info(f"Giving up on background task: {task}")
        # task.cancel()

    return dfs


loop = asyncio.get_event_loop()
results = loop.run_until_complete(main())

