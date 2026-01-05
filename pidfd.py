#!/usr/bin/env python3

"""
    PIDFDs

    pidfd = os.pidfd_open(process.pid)
    signal.pidfd_send_signal(pidfd, signal.SIGINT)
"""

import os
import time
import signal
import subprocess


def spawn(cmd):
    process = subprocess.Popen(
        cmd,
        stdout = subprocess.PIPE,
        stderr = subprocess.PIPE,
        shell = True,
    )
    process.pidfd = os.pidfd_open(process.pid)
    return process


def status(process):
    code = process.poll()
    status = signal.strsignal(-code) if code else 'Alive'
    return status


# start a bunch of sleep processes

processes = []
for n in range(200):
    p = spawn(f"sleep {n}")
    processes.append(p)

time.sleep(1)

for p in processes:
    print(p.pid, status(p))
    try:
        signal.pidfd_send_signal(p.pidfd, signal.SIGINT)
    except ProcessLookupError as e:
        print(p.pid, type(e).__name__)
    else:
        p.wait()
        print(p.pid, status(p))
