#!/usr/bin/env python3

# 1. On the 'server', which can be yourself, run:
# dispynode.py -i 127.0.0.1 -p 9999 -d

import time
import random

import dispy

# simple program that distributes 'compute' function' to each node running 'dispynode'

def compute(n):
    time.sleep(n)
    # dispy_node_name is name of server where this computation is being executed
    return (dispy_node_name, n)

if __name__ == '__main__':

    cluster = dispy.JobCluster(compute, [('127.0.0.1', 9999)], ip_addr = '127.0.0.1')

    jobs = []

    for i in range(10):
        # schedule execution of 'compute' on a node (running 'dispynode')
        # with a parameter (random number in this case)
        job = cluster.submit(random.randint(1, 2))
        jobs.append(job)

    # cluster.wait() # wait for all scheduled jobs to finish

    for job in jobs:

        host, n = job() # waits for job to finish and returns results

        print(f'{host} ({job.ip_addr}) executed job {job.id} at {job.start_time} with {n}')

        # other fields of 'job' that may be useful:
        # print(job.stdout, job.stderr, job.exception, job.ip_addr, job.start_time, job.end_time)

    cluster.print_status()
