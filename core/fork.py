#!/usr/bin/python

# Using the fork() syscall

import os

def childExec():
    print("CHILD: My pid is os.getpid() == %s" % os.getpid())
    print("CHILD: My value of the pid variable is %s" % pid)
    print("CHILD: Now I'll open banshee for you.")
    os.system('banshee &> /dev/null')

def parentExec(enslaveChild):
    print("PARENT: My pid is os.getpid() == %s" % os.getpid())
    print("PARENT: My value of the pid variable is %s" % pid)
    print("PARENT: Now I'll open gimp for you.")
    if enslaveChild:
        os.system('gimp &> /dev/null')

pid = os.fork()         # os.fork() clones current process
if pid == 0:            # if the pid is 0, 
    childExec()         # then we're in the child process
else:                   # otherwise,
    parentExec(False)   # we're in the parent process

# SUMMARY
# If enslaveChild is true,
#  (a) The terminal hangs, because gimp is running
#  (b) Killing gimp with ^C kills banshee too!
# If enslaveChild is false,
#  (a) The terminal doesn't hang, & parentExec exits
#  (b) Closing the terminal we used to call ./fork.py preserves banshee!
