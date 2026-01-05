#!/usr/bin/env python3

"""
    100:1           100:2           100:3
                     |                |
                    101:1           102:1
"""

import os
import sys
import time
import pickle
import signal
import _thread
import threading
import concurrent.futures
import multiprocessing as mp
from concurrent.futures import Future, as_completed

import pids

class DestinyChildError(Exception):
    pass

class Destiny(Future):

    task_factory = None

    def __init__(self, fn, *args, **kwds):
        self.fn = fn
        self.args = args
        self.kwds = kwds
        self._birth_context = pids.context()
        self._birth_pid = os.getpid()
        self._birth_tid = _thread.get_native_id()
        self._setter_context = None
        self._setter = self.task_factory(target=self._run_setter)
        super().__init__()

    def start(self):
        self._setter.start()
        return self

    def join(self):
        self._setter.join()
        return self

    def _run_setter(self):
        self._setter_context = pids.context()
        self._setter_pid = os.getpid()
        self._setter_tid = _thread.get_native_id()
        try:
            result = self.fn(*self.args, **self.kwds)
        except BaseException as exc:
            self.set_exception(exc)
        else:
            self.set_result(result)

    def __repr__(self):
        bits = [f"{self.__class__.__name__}(\n"
                f"  birth:   {self._birth_context},\n"
                f"  setter:  {self._setter_context},\n"
                f"  current: {pids.context()},\n"
                f"  status:  setter.is_alive(): {self._setter.is_alive()}"
                f")"
        ]
        return ''.join(bits)

    def result(self):
        #return super().result()
        interval = sys.getswitchinterval()
        while True:
            if not self.is_alive():
                if not self.done():
                    os.system("touch /home/jason/Desktop/death")
                    raise DestinyChildError('Setter task died')
                else:
                    return super().result()
            else:
                time.sleep(interval)
                #print(self)

    def send_signal(self, signum=signal.SIGINT):
        return signal.pthread_kill(self.setter_id(), signum)

    def is_alive(self):
        a = self._setter.is_alive()
        b = self._setter in threading.enumerate()
        c = self._setter_pid == os.getpid()
        return a and b and c

    def setter_id(self):
        raise NotImplementedError


class ThreadDestiny(Destiny):

    task_factory = threading.Thread

    def setter_id(self):
        return self._setter.native_id

class ProcessDestiny(Destiny):

    task_factory = mp.Process

    def setter_id(self):
        return self._setter.pid

