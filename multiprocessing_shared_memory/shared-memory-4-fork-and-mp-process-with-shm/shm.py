#!/usr/bin/env python3

__all__ = [
    'create',
    'attach',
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


def create(name, size):
    """ Create a new shared memory object. size is measured in bytes. """
    shm = shared_memory.SharedMemory(name=name, create=True, size=size)
    return shm

def attach(name):
    shm = shared_memory.SharedMemory(name=name, create=False)
    return shm

def close(name):
    attach(name).close()

def unlink(name):
    attach(name).unlink()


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

