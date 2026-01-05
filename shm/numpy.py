#!/usr/bin/env python3

__all__ = [
    'array',
]

import numpy as np

from .core import SharedMemory


class array(np.ndarray):

    _header_size = 8

    def __new__(cls, name, dtype, num_elements):
        dtype_size = dtype().nbytes
        bufsize = num_elements*dtype_size + cls._header_size
        shm = SharedMemory(name, create=True, size=bufsize)
        header = shm.buf[:cls._header_size]
        dtype_name = dtype.__name__.encode()
        header[:] = dtype_name + b'\x00'*(cls._header_size-len(dtype_name))
        buffer = shm.buf[cls._header_size:]
        self = np.ndarray.__new__(cls, num_elements, dtype=dtype, buffer=buffer)
        self.shm = shm
        return self

    @classmethod
    def attach(cls, name):
        shm = SharedMemory(name=name, create=False)
        header = shm.buf[:cls._header_size]
        buffer = shm.buf[cls._header_size:]
        dtype_name = header.tobytes()
        dtype_name = dtype_name[:dtype_name.find(b'\x00')].decode()
        dtype = getattr(np, dtype_name)
        dtype_size = dtype().nbytes
        size = shm.size - cls._header_size
        num_elements = size // dtype_size
        self = np.ndarray.__new__(cls, num_elements, dtype=dtype, buffer=buffer)
        self.shm = shm
        return self

