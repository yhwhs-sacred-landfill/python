#!/usr/bin/env python3

import os, sys, random, time
import signal
import shutil

# Note: Can't be sure the non-atomic data storage isn't fucking us up.
# Read in all of cracklib and call echo for each.
# Make sure we're not losing any

def child_died(a,b):
    print(f"Child died: {a}, {b}")

signal.signal(signal.SIGCHLD, child_died)

def spawn_child(cmd, *args):
    pid = os.fork()
    if pid is 0: # child
        os.execl(shutil.which(cmd), cmd, *args)
    else:        # parent
        return pid

pids_born = []
pids_born.append(spawn_child("xcowsay", "Testing"))
pids_born.append(spawn_child("xcowsay", "Well hello there"))
pids_born.append(spawn_child("xcowsay", "And hello to you too"))

print(pids_born)

pids_dead = []

# This is *nice*! os.wait() seems to be accessing a *queue* of terminated children,
# so it returns all children even if all the children died before the first os.wait() call!
while len(pids_dead) < len(pids_born):
    (pid, status) = os.wait()
    pids_dead.append(pid)
    print(f"{pid} exited with status {status}")

print("All done!")
