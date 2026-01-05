#!/usr/bin/python3

import multiprocessing as mp
import threading as th
from threading import Thread
from multiprocessing import Process
from time import sleep

N = 10
sleeptime = 5

def life(i):
    print("Birth %s" % i)
    sleep(sleeptime)
    print("Death %s" % i)


# Threads: Manually locking until everyone is done
def exec_threads():
    threads = [Thread(target=life, args=(i,)) for i in range(N)]
    for t in threads: 
        t.start()
    while any([t.is_alive() for t in threads]): 
        pass
    print("DONE")


# Threads: Using join() to lock for us until everyone is done
def exec_threads_join():
    threads = [Thread(target=life, args=(i,)) for i in range(N)]
    for t in threads: 
        t.start()
    for t in threads: 
        t.join()
    print("DONE")


def exec_threads_listcomp():
    threads = [Thread(target=life, args=(i,)) for i in range(N)]
    [t.start() for t in threads]
    [t.join()  for t in threads]
    print("DONE")


# Processes: Manually locking until everyone is done
def exec_procs():
    procs = [Process(target=life, args=(i,)) for i in range(N)]
    for p in procs: 
        p.start()
    while any([p.is_alive() for p in procs]): 
        pass
    print("DONE")


# Processes: Using join() to lock for us until everyone is done
def exec_procs_join():
    procs = [Process(target=life, args=(i,)) for i in range(N)]
    for p in procs: 
        p.start()
    for p in procs: 
        p.join()
    print("DONE")


def exec_procs_listcomp():
    procs = [Process(target=life, args=(i,)) for i in range(N)]
    [p.start() for p in procs]
    [p.join() for p in procs]
    print("DONE")


# Synchronizing the processes without explicitly naming them
def exec_procs_active_children():
    [Process(target=life, args=(i,)).start() for i in range(N)]
    [p.join() for p in mp.active_children()]
    print("DONE")


def exec_procs_terminate_half():
    [Process(target=life, args=(i,)).start() for i in range(N)]
    [p.terminate() for p in mp.active_children()[0:5]]
    [p.join() for p in mp.active_children()]
    print("DONE")


# We'll always be missing one death, though we can't be sure which.
# It usually happens to be 9, for whatever reason.
def exec_procs_terminate_specific():
    [Process(target=life,args=(i,)).start() for i in range(N)]
    [p.terminate() for p in mp.active_children() if '0' in p.name]
    [p.join() for p in mp.active_children()]
    print("DONE")


# Making sure we know which ones we're killing by naming them
# Notice: there's no "Death 0" here
def exec_procs_terminate_by_name():
    [Process(target=life,args=(i,),name=str(i)).start() for i in range(N)]
    [p.terminate() for p in mp.active_children() if p.name == '0']
    [p.join() for p in mp.active_children()]
    print("DONE")

# exec_threads()
# exec_threads_join()
# exec_threads_listcomp()

# exec_procs()
# exec_procs_join()
# exec_procs_listcomp()
# exec_procs_active_children()
# exec_procs_terminate_half()
# exec_procs_terminate_specific()
# exec_procs_terminate_by_name()

#####################################################

# Threads vs Processes: Dealing with shared resources

global var
var = 0

def inc():
    global var
    var += 1
    print(var)

def exec_threads_shared_variable():
    threads = [Thread(target=inc) for i in range(N)]
    [t.start() for t in threads]
    [t.join() for t in threads]
    print("DONE")

def exec_procs_shared_variable():
    procs = [Process(target=inc) for i in range(N)]
    [p.start() for p in procs]   
    [p.join() for p in procs]
    print("DONE")

# exec_threads_shared_variable()    # Threads all share the same variable
# exec_procs_shared_variable()      # Procs each get their own variable
