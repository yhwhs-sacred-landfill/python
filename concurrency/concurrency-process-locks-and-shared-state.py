#!/usr/bin/env python3

import os
import sys
import time
import multiprocessing as mp
#import threading as mp

lock = mp.Lock()
filename = 'history.txt'

def _increment_counter_unlocked():

    proc_name = mp.current_process().name

    if not os.path.exists(filename):
        with open(filename, 'w') as fp:
            fp.write(f"{proc_name},0\n")

    with open(filename, 'r') as fp:
        lines = fp.read().splitlines()

    last_line = lines[-1]
    prev_name, prev_value = last_line.split(',')
    if prev_name == proc_name:
        return
    prev_value = int(prev_value.strip())
    next_value = prev_value + 1

    with open(filename, 'a') as fp:
        fp.write(f"{proc_name},{next_value}\n")

def increment_counter():
    lock.acquire()
    _increment_counter_unlocked()
    lock.release()

def handle_interrupt(f):

    def wrapped(*args, **kwargs):
        try:
            return f(*args, **kwargs)
        except KeyboardInterrupt:
            proc = mp.current_process()
            #proc.close()
            print(f"\b\bProcess {proc.name} dying happily.")
            return

    return wrapped

@handle_interrupt
def worker():
    while True:
        increment_counter()

@handle_interrupt
def main():
    ps = [mp.Process(target = worker) for _ in range(10)]
    [p.start() for p in ps]
    time.sleep(10)
    [p.terminate() for p in ps]
    print(f"All done!")

if __name__ == '__main__':
    main()
