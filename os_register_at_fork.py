#!/usr/bin/env python3

import os
import sys
import time
import random
import signal

def before():
    print(f"before: pid is {os.getpid()}")

def after_in_child():
    print(f"after_in_child: pid is {os.getpid()}")

def after_in_parent():
    print(f"after_in_parent: pid is {os.getpid()}")

os.register_at_fork(before=before)
os.register_at_fork(after_in_child=after_in_child)
os.register_at_fork(after_in_parent=after_in_parent)

parent_pid = os.getpid()
children = set()

for n in range(5):
    r, w = os.pipe2(os.O_NONBLOCK)
    r = os.fdopen(r, 'r')
    w = os.fdopen(w, 'w')
    pid = os.fork()
    if pid == 0:
        msg = r.read()
        self_pid = os.getpid()
        print(f"child: pid is {self_pid}, parent said {msg!r}")
        os._exit(0)
    else:
        w.write(f"Hello child, your pid is {pid}")
        w.flush()
        children.add(pid)
        print(f"parent: pid is {os.getpid()}, child is {pid}")


# parent

# Show that children not yet waited for are zombies.
time.sleep(0.01)
pids = '|'.join(list(map(str, children)))
popen = os.popen(f"ps aux | grep -v grep | grep -E '{pids}'")
pscmd = popen.read().strip()
children.add(popen._proc.pid) # add the popen command
print(pscmd) # we can see the child is now a zombie

while children:
    pid, wstatus = os.waitpid(0, os.WNOHANG)
    if pid == 0:
        continue
    status = os.WEXITSTATUS(wstatus)
    children.remove(pid)
    print(f"parent: waitpid completed, child {pid} exited with status {status}.")

