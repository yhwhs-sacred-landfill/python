#!/usr/bin/python3

import time
import numpy as np
import multiprocessing as mp

evens, odds = mp.Pipe()

# mp.Pipe() allows for two-way interprocess communication
# where both participants can read *and* write.

def run_odds(self, other):
    n = 1
    while True:
        self.send(n)
        n += 2
        if self.poll():
            data = self.recv()
            print(f"in odds, got data from evens: {data}")
        time.sleep(0.1)

def run_evens(self, other):
    n = 0
    while True:
        self.send(n)
        n += 2
        if self.poll():
            data = self.recv()
            print(f"in evens, got data from odds: {data}")
        time.sleep(0.1)

a = mp.Process(target=run_evens, args=(evens, odds))
b = mp.Process(target=run_odds,  args=(odds, evens))
ps = [a,b]

[p.start() for p in ps]
[p.join() for p in ps]
