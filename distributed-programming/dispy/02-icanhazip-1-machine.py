#!/usr/bin/env python3

# 1. On the 'server', which can be yourself, run:
# dispynode.py -i 127.0.0.1 -p 9999 -d

import dispy

def fetch(url):
    import requests # Note: The requests module must be imported here
    result = requests.get(url).content.decode().strip()
    return (dispy_node_name, result)


if __name__ == '__main__':

    cluster = dispy.JobCluster(fetch, [('127.0.0.1', 9999)], ip_addr = '127.0.0.1')

    jobs = []

    for n in range(100):
        # schedule execution of 'compute' on a node (running 'dispynode')
        # with a parameter (random number in this case)
        job = cluster.submit('http://icanhazip.com')
        jobs.append(job)

    # cluster.wait() # wait for all scheduled jobs to finish

    for job in jobs:

        #output = job()
        #if output is None:
        #    print(f"Output is None")
        #    continue

        hostname, result = job() # waits for job to finish and returns result
        #job_result = job()
        #if job_result is None:
        #    __import__('IPython').embed()

        print(f'{hostname} ({job.ip_addr}) executed job {job.id} and got result: {result}')

        # other fields of 'job' that may be useful:
        # job.stdout, job.stderr, job.exception, job.ip_addr, job.start_time, job.end_time

    cluster.print_status()
