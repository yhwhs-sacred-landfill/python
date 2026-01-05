#!/usr/bin/env python3

import os
import sys
import json
import asyncio
import aiohttp
import aiofiles
import subprocess
import concurrent.futures


def compress_filename(filename):
    subprocess.call(["gzip", filename])


async def worker(session, queue, pool):

    """ asyncio data fetcher: now with consent! :D """

    max_attempts = 3

    while True:

        job = await queue.get()

        url, ticker, attempt = job['url'], job['ticker'], job.get('attempt', 0)

        filename = f"{ticker}.csv"

        if os.path.exists(f"{filename}.gz"):
            print(f"File {filename}.gz already exists. Moving on.")
            queue.task_done()
            continue

        try:

            async with session.get(url) as response:

                assert response.status == 200

                content = await response.read()

                async with aiofiles.open(filename, mode = 'wb+') as fp:
                    await fp.write(content)

                pool.submit(compress_filename, filename)

                queue.task_done()

        except Exception as e:

            if attempt < max_attempts:

                print(f'Job for {ticker} failed on attempt {attempt}. Re-queueing job.')

                job['attempt'] = attempt + 1

                queue.put_nowait(job)

            else:

                print(f"Job for {ticker} failed too many times. Giving up.")

                queue.task_done()

        print(f'Done fetching data for {ticker}')


async def main():

    queue = asyncio.Queue()

    loop = asyncio.get_running_loop()

    session = aiohttp.ClientSession(loop = loop, read_timeout = 300)

    pool = concurrent.futures.ProcessPoolExecutor(max_workers = 2)

    data_dir = 'kibot-data'

    jobs = json.load(open('kibot-links.json'))

    [queue.put_nowait(job) for job in jobs]

    os.makedirs(data_dir, exist_ok = True)

    os.chdir(data_dir)

    kibot_penis_centimeters = 5

    tasks = [asyncio.create_task(worker(session, queue, pool)) for _ in range(kibot_penis_centimeters)]

    # Wait until the queue is fully processed.
    await queue.join()

    # Cancel our worker tasks.
    for task in tasks:
        task.cancel()

    # Wait until all worker tasks are cancelled.
    await asyncio.gather(*tasks, return_exceptions = True)

    await session.close()


asyncio.run(main())
