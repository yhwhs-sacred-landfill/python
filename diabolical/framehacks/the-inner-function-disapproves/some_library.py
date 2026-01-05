#!/usr/bin/env python3

import os
import re
import sys
import dis

# how to run asserts on the code that *called* you.

class Callback:

    def __init__(self, strict = False):
        self.strict = strict
        self.traced_frames = []
        sys.settrace(self)

    def __call__(self, frame, event, arg):

        if any(frame.f_code == traced_frame.f_code for traced_frame in self.traced_frames):

            variables = dict(zip(frame.f_code.co_varnames, frame.f_code.co_consts))

            prefix = f"{frame.f_code.co_name} {frame.f_lineno:05d}"
            # print(f"{prefix}: event = {event}, arg = {arg}, locals = {frame.f_locals}")

            if self.strict:

                if any(x == 'fuck' for x in frame.f_locals.keys()):
                    print(f"The variable name 'fuck' is prohibited. Terminating program.")
                    os._exit(0)

                if any(x == 69 for x in frame.f_locals.values()):
                    print(f"The number 69 is prohibited. Terminating program.")
                    os._exit(0)

        else:
            pass
            # print('wait for it...')

        return self

    def trace(self, frame):
        self.traced_frames.append(frame)


callback = Callback(strict = True)


def what():
    frame = sys._getframe(1)
    while frame is not None:
        callback.trace(frame)
        frame = frame.f_back


