#!/usr/bin/env python3

import time
import queue
import multiprocessing as mp

from collections import Counter
from collections import defaultdict
from celery_worker import count_words

before = time.time()

url = 'https://en.wikipedia.org/wiki/Special:Random'
job_args = [url for _ in range(50)]
num_jobs = len(job_args)
job_queue = queue.Queue(maxsize = num_jobs)
[job_queue.put(count_words.delay(job_arg)) for job_arg in job_args]
results = []

from celery import group
result = group(urlopen.s(url) for url in LIST_OF_URLS).apply_async()
for incoming_result in result.iter_native():
    print(incoming_result)


while True:
    if job_queue.qsize() == 0:
        break
    async_result = job_queue.get()
    try:
        result = async_result.get(timeout = 0.001)
        print(f"Got response from {async_result.id}")
        results.append(result)
    except:
        print(f"Job id {async_result.id} not ready. Placing back on queue.")
        job_queue.put(async_result)

merged_result = defaultdict(int)
for result in results:
    for key, value in result.items():
        merged_result[key] += value

after = time.time()
duration = after - before

print(f"Processing jobs took {duration}")

final_result = Counter(merged_result)

print(final_result.most_common(10))

__import__('IPython').embed()
