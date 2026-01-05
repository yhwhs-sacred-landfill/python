#!/usr/bin/env python3

import os
import sys
import time
import signal
import subprocess
from collections import deque

def spawn(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE):
    p = subprocess.Popen(cmd, shell=True, stdin=stdin, stdout=stdout, stderr=stderr)
    return p

def processes(cmds):
    return [spawn(cmd) for cmd in cmds]

cmds = ["curl -s icanhazip.com" for n in range(10)]
procs = processes(cmds)

while True:
    done = [p.poll() is not None for p in procs]
    print(done)
    if all(done):
        break

returncodes = [p.returncode for p in procs]
print(returncodes)

p1 = spawn("cat /etc/hosts")
p2 = spawn("grep -P '(\d{1,3}[.]){3}(\d{1,3})'", stdin=p1.stdout)
for line in p2.stdout:
    print(line.decode().strip())


