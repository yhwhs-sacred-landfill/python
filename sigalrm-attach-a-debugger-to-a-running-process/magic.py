#!/usr/bin/env python3

# attach() { pkill -SIGUSR1 -f "python3? .*?${1}"; }
# detach() { pkill -SIGUSR2 -f "python3? .*?${1}"; }

import pdb
import time
import signal

class rc:
    shell_on_alarm = False
    alarm_frequency = 1

def sigusr1_handler(sig, frame):
    rc.shell_on_alarm = True
    return

def sigusr2_handler(sig, frame):
    rc.shell_on_alarm = False
    return

def sigalrm_handler(sig, frame):
    if rc.shell_on_alarm:
        pdb.Pdb().set_trace(frame)
    else:
        signal.alarm(rc.alarm_frequency)
    return

def install():
    signal.signal(signal.SIGUSR1, sigusr1_handler)
    signal.signal(signal.SIGUSR2, sigusr2_handler)
    signal.signal(signal.SIGALRM, sigalrm_handler)
    signal.alarm(rc.alarm_frequency)

