#!/usr/bin/python3

import os
import time
import random
import pandas as pd
import multiprocessing as mp

def get_memory():
    cmd = """free -mh | grep '^Mem:' | tr -s ' ' | cut -f 3 -d ' '"""
    memory = os.popen(cmd).read().strip('\n')
    return f"Used memory: {memory}"


def use_memory_from_disk(secs = 5):

    process = mp.current_process()

    big_fucking_file = 'big-fucking-file'

    memory = open(big_fucking_file, 'rb').read()

    secs = 5
    while secs > 0:
        print(f"{get_memory()}. {process.name}: Dying in {secs} seconds.")
        secs -= 1
        time.sleep(1)

    print(f"{get_memory()}. {process.name}: Done")


def use_memory(memory, secs = 1):

    process = mp.current_process()

    location = random.randrange(0, 10000)

    print(f"{get_memory()}. After fork, before slice.")

    new_memory = memory[location:] + memory[:location]

    print(f"{get_memory()}. After fork, after slice.")

    while secs > 0:
        print(f"{get_memory()}. {process.name}: Dying in {secs} seconds.")
        secs -= 1
        time.sleep(1)

    print(f"{get_memory()}. {process.name}: Done")

    return new_memory


print(f"{get_memory()}. Before.")

num_processes = 2

big_fucking_file = 'big-fucking-file'

memory = open(big_fucking_file, 'rb').read()

print(f"{get_memory()}. After read, before list creation.")

args = [memory]*num_processes

print(f"{get_memory()}. After list creation, before fork.")

with mp.Pool(mp.cpu_count()) as pool:
    results = pool.map(use_memory, args)

print(f"{get_memory()}. After fork returned.")

del memory

print(f"{get_memory()}. After del memory.")

del args

print(f"{get_memory()}. After del args.")


for n in range(len(results)):
    del results[0]
    print(f"{get_memory()}. After del results[{n}].")

__import__('IPython').embed()

