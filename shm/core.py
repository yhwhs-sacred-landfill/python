#!/usr/bin/env python3

__all__ = [
    'SharedMemory',
    'create',
    'attach',
    'close',
    'unlink',
]

import os
import mmap
import _posixshmem

class SharedMemory:

    _flags = os.O_RDWR
    _mode  = 0o600
    _fd    = -1

    def __init__(self, name, create=False, size=0):
        if size < 0:
            raise ValueError("size must be a positive integer")
        if size == 0 and create:
            raise ValueError("cannot create shared memory of size zero")
        if create:
            self._flags |= os.O_CREAT | os.O_EXCL
        if name is None and not create:
            raise ValueError("name can only be None if create=True")

        self._name = name

        self._fd = _posixshmem.shm_open(
            self._name,
            self._flags,
            mode=self._mode
        )
        try:
            if create:
                os.ftruncate(self._fd, size)
            stats = os.fstat(self._fd)
            size = stats.st_size
            self._mmap = mmap.mmap(self._fd, size)
        except OSError:
            self.unlink()
            raise

        self._size = size
        self._buf = memoryview(self._mmap)

    def __del__(self):
        try:
            self.close()
        except OSError:
            pass

    def __reduce__(self):
        return (self.__class__, (self.name, False, self.size))

    def __repr__(self):
        return f'{self.__class__.__name__}({self.name!r}, size={self.size})'

    @property
    def buf(self):
        "A memoryview of contents of the shared memory block."
        return self._buf

    @property
    def name(self):
        "Unique name that identifies the shared memory block."
        return self._name

    @property
    def size(self):
        "Size in bytes."
        return self._size

    def close(self):
        """Closes access to the shared memory from this instance but does
        not destroy the shared memory block."""
        if self._buf is not None:
            self._buf.release()
            self._buf = None
        if self._mmap is not None:
            self._mmap.close()
            self._mmap = None
        if self._fd >= 0:
            os.close(self._fd)
            del self._fd

    def unlink(self):
        _posixshmem.shm_unlink(self._name)


def create(name, size):
    """ Create a new shared memory object. size is measured in bytes. """
    shm = SharedMemory(name=name, create=True, size=size)
    return shm

def attach(name):
    shm = SharedMemory(name=name, create=False)
    return shm

def close(name):
    attach(name).close()

def unlink(name):
    attach(name).unlink()


