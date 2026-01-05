#!/usr/bin/env python3

import sys
import asyncio
import traceback

def inner():

    frame = sys._getframe(0)

    frame.f_back.f_locals['y'] = 42

    # this gives the same behavior
    # exec('y = 42', frame.f_back.f_locals)

def outer():

    x = 3

    inner()

    z = locals()['y']

    # THIS line crashes it XD

    # y = z

    try:
        print(f"x is {x}")
    except:
        print("No x")

    try:
        print("y is", z)
    except:
        print("No y")


def f():

    outer()

f()

try:
    print(f"global y is {y}")
except:
    print("No y in globals")

