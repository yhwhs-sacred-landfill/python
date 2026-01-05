#!/usr/bin/env python3

# 1. On the servers, run:
# dispynode.py -i 10.50.20.60 -p 9999 -d
# dispynode.py -i 10.50.20.79 -p 9999 -d
# where the IPs in question are each server's IP.

# 2. Run this on the client.

import os
import sys
import socket
import shutil
import subprocess

import dispy

def get_local_ip():
    return os.popen("hostname -I | cut -f1 -d' '").read().strip()

def get_hostnames():
    return {'ws1': '10.50.20.79', 'ws2': '10.50.20.59', 'ws3': '10.50.20.58', 'ws4': '10.50.20.56'}
    #return {f'ws{n}' : socket.gethostbyname(f'ws{n}.avlab.local') for n in (1,2,3,4)}

def get_my_hostname():
    hostname = os.popen('hostname').read().strip().lower()
    if '-' in hostname:
        return hostname.replace('avlabs-', '')
    else:
        return hostname


def run_server(ip, port, blocking = True):
    if blocking:
        runner = subprocess.run
    else:
        runner = subprocess.Popen
    return runner(['dispynode.py', '-i', f'{ip}', '-p', f'{port}', '-d'])


def fetch(url):
    import time
    import random
    import requests # Note: The requests module must be imported here
    result = requests.get(url).content.decode().strip()
    #time.sleep(0.1 * random.randint(1, 3))
    return (dispy_node_name, result)


def main():

    SERVER_PORT = 9999

    NUM_WORKERS_PER_NODE = 3

    cruft_dir = '/tmp/dispy/node/'
    if os.path.exists(cruft_dir):
        shutil.rmtree(cruft_dir)

    hostnames = get_hostnames()

    hostname = get_my_hostname()

    my_ip = get_local_ip()

    if hostname != 'ws4':
        assert hostname in {'ws1', 'ws2', 'ws3'}
        print(f"Hostname is {hostname}: running dispynode.")
        run_server(my_ip, SERVER_PORT, blocking = True)
        sys.exit(0)

    assert hostname == 'ws4'

    #server_process = run_server(my_ip, SERVER_PORT, blocking = False)

    print(f"Hostname is {hostname}: creating cluster.")

    server_nodes = [(hostnames[f'ws{n}'], SERVER_PORT, NUM_WORKERS_PER_NODE) for n in (1,2,3,4)]

    cluster = dispy.JobCluster(fetch, server_nodes, ip_addr = my_ip)

    jobs = []

    for n in range(1000):
        # schedule execution of 'compute' on a node (running 'dispynode')
        # with a parameter (random number in this case)
        job = cluster.submit('http://icanhazip.com')
        jobs.append(job)

    # cluster.wait() # wait for all scheduled jobs to finish

    for job in jobs:

        hostname, result = job() # waits for job to finish and returns result

        print(f'{hostname} ({job.ip_addr}) executed job {job.id} and got result: {result}')

        # other fields of 'job' that may be useful:
        # job.stdout, job.stderr, job.exception, job.ip_addr, job.start_time, job.end_time

    cluster.print_status()

    #server_process.terminate()

if __name__ == '__main__':

    try:
        main()
    except KeyboardInterrupt:
        cruft_dir = '/tmp/dispy/node/'
        if os.path.exists(cruft_dir):
            shutil.rmtree(cruft_dir)

