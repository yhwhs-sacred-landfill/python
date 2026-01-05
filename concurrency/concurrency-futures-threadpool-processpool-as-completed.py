#!/usr/bin/env python3

import time
import random

from concurrent.futures import as_completed
from concurrent.futures import ThreadPoolExecutor
from concurrent.futures import ProcessPoolExecutor

def do_stuff(n):

    delay = random.randint(1, 10)

    time.sleep(0.1 * delay)

    print(f"do_stuff: job {n} finished")

    return delay

def do_next_stuff(n):

    delay = random.randint(1, 10)

    time.sleep(0.1 * delay)

    print(f"do_next_stuff: job {n} finished")

    return delay


pool1 = ProcessPoolExecutor(max_workers = 4)
pool2 = ProcessPoolExecutor(max_workers = 4)

jobs = range(100)

futures = []

for job in jobs:

    future = pool1.submit(do_stuff, job)

    futures.append(future)

for future in as_completed(futures):

    result = future.result()

    pool2.submit(do_next_stuff, result)


