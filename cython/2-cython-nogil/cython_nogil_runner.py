#!/usr/bin/env python3

import pyximport
pyximport.install()

import cython_module

from threading import Thread

threads = [Thread(target = cython_module.cpu_bound_task) for _ in range(16)]

[t.start() for t in threads]

[t.join() for t in threads]
