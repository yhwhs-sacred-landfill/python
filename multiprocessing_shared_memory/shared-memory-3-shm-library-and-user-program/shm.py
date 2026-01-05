#!/usr/bin/env python3

__all__ = [
    'create',
    'attach',
    'ls',
    'get',
    'close',
    'unlink',
    'array',
]

import os
import sys
import atexit
import functools
import subprocess
import multiprocessing as mp
import multiprocessing.shared_memory as shared_memory

buffers = {}

def create(name, size):
    """ Create a new shared memory object. size is measured in bytes. """
    if name in buffers:
        raise FileExistsError(f"Shared memory object already exists: {name!r}")
    shm = shared_memory.SharedMemory(name=name, create=True, size=size)
    buffers[name] = shm
    return shm

def attach(name):
    """ Attach to an existing shared memory object by name. """
    shm = shared_memory.SharedMemory(name=name, create=False)
    return shm

def ls():
    return sorted(buffers.keys())

def get(name):
    if name not in buffers:
        raise FileNotFoundError(f"Shared memory object does not exist: {name!r}")
    return buffers[name]

def close(name):
    if name not in buffers:
        raise FileNotFoundError(f"Shared memory object does not exist: {name!r}")
    buffers[name].close()

def unlink(name):
    if name not in buffers:
        raise FileNotFoundError(f"Shared memory object does not exist: {name!r}")
    buffers[name].unlink()
    del buffers[name]


### shared memory array

import numpy as np

class array(np.ndarray):

    def __new__(cls, name, dtype, num_elements):
        dtype_size = dtype().nbytes
        bufsize = num_elements*dtype_size
        shm = create(name, bufsize)
        self = np.ndarray.__new__(cls, num_elements, dtype=dtype, buffer=shm.buf)
        self.shm = shm
        return self

    @classmethod
    def attach(cls, name, dtype):
        dtype_size = dtype().nbytes
        shm = attach(name)
        num_elements = shm.size // dtype_size
        self = np.ndarray.__new__(cls, num_elements, dtype=dtype, buffer=shm.buf)
        self.shm = shm
        return self

