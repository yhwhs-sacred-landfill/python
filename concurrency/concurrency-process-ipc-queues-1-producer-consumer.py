#!/usr/bin/env python3

import time
import random

from multiprocessing import Queue
from multiprocessing import Process

def producer(q):

    print(f"Starting producer")

    while True:

        delay = 0.1 * random.randint(1, 10)

        time.sleep(delay)

        print(f"producer made {delay}")

        q.put(delay)


def consumer(q):

    print(f"Starting consumer")

    while True:

        result = q.get()

        time.sleep(result / 2)

        print(f"consumer got {result}")


q = Queue(100)

Process(target = consumer, args = (q,)).start()
Process(target = producer, args = (q,)).start()
print("What am I doing here?")
