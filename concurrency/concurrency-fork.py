#!/usr/bin/python3

# Using the fork() syscall

import os

def childExec():
    print(f"CHILD: My pid is {os.getpid()}")
    print(f"CHILD: My value of the pid variable is {pid}")
    print(f"CHILD: Now I'll open rhythmbox for you.")
    os.system('rhythmbox &> /dev/null')

def parentExec(enslaveChild):
    print(f"PARENT: My pid is {os.getpid()}")
    print(f"PARENT: My value of the pid variable is {pid}")
    print(f"PARENT: Now I'll open gimp for you.")
    if enslaveChild:
        os.system('gimp &> /dev/null')

pid = os.fork()         # os.fork() clones current process
if pid == 0:            # if the pid is 0, 
    childExec()         # then we're in the child process
else:                   # otherwise,
    parentExec(True)    # we're in the parent process

