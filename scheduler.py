#!/usr/bin/python3

import os
import time
import sched

START_TIME = time.time()

scheduler = sched.scheduler(time.time, time.sleep)

def print_time(arg = 'default'):
    print(f"In print_time, time is {time.time()}, arg is {arg}")

def cowsay(msg = "Hello!"):
    os.system(f"""cowsay "{msg}";""")

def schedule_events():
    print(f"Entering schedule_events, time is {time.time()}")
    # scheduler.enter(time, priority, action, argument = (...), kwargs = {...})
    scheduler.enter(10, 1, print_time)
    scheduler.enter(5,  2, print_time, argument = ('positional',))
    scheduler.enter(5,  1, print_time, kwargs   = {'arg': 'keyword'})

    scheduler.enterabs(START_TIME + 7,  1, cowsay, kwargs = {'msg': 'Sup bitches?'})

    scheduler.run()
    print(f"Leaving schedule_events, time is {time.time()}")

schedule_events()
