#!/usr/bin/env python3

__all__ = (
    'FLock',
)

import os
import sys
import fcntl
import weakref

class FLock:

    """
        A named IPC mutex that is automatically released when the
        owner process dies, even if the process is killed via SIGKILL.

        * persistent=True causes the lock to remain alive (and locked)
          even when all other references to it are gone. The lock will
          then be released either (1) when it is recreated by name within
          the same process and then released, or (2) when the owner proces
          exits.
    """

    weak_instances = weakref.WeakValueDictionary()
    strong_instances = {}

    def __new__(cls, name=None, *, path=None, persistent=False):

        if path is None and name is None:
            raise ValueError(f"Must specify either path or name.")

        if path is not None and name is not None:
            raise ValueError(f"Must specify either path or name.")

        if sys.platform == 'linux':
            dirname = '/dev/shm'
        else:
            dirname = '/tmp/shm'

        if path is None:
            path = os.path.join(dirname, name)

        if persistent:
            instances = cls.strong_instances
        else:
            instances = cls.weak_instances
            # Locks created by fcntl.flock are bound to file descriptors within a process.
            # using cls.weak_instances makes sure that they're bound to pathnames.
            # This allows a lock that is created in multiple places within a process
            # (with the same name) to refer to a single lock, rather than multiple locks.
            # Therefore, cls.weak_instances is helpful even for non-persistent locks,
            # in that it binds the lock to a pathname instead of a the file descriptor.

        try:
            return instances[path]
        except KeyError:
            pass

        os.makedirs(dirname, exist_ok=True)
        os.makedirs(os.path.dirname(path), exist_ok=True)

        self = object.__new__(cls)
        self.name = name
        self.path = path
        self._fp = open(self.path, 'w+')
        self._is_ours = False

        # register the lock as a weak or strong instance
        instances[path] = self

        return self

    def acquire(self, block=True):
        if block:
            op = fcntl.LOCK_EX
        else:
            op = fcntl.LOCK_EX | fcntl.LOCK_NB
        try:
            fcntl.flock(self._fp, op)
        except BlockingIOError:
            acquired = False
        else:
            acquired = True
            self._is_ours = True
        return acquired

    def release(self):
        if not self._is_ours:
            raise RuntimeError(f"Cannot release a FLock not owned by this process.")
        try:
            fcntl.flock(self._fp, fcntl.LOCK_UN)
        except:
            released = False
        else:
            released = True
            self._is_ours = False
        return released

    def __del__(self):
        self._fp.close()

    def __enter__(self):
        self.acquire()

    def __exit__(self, ty, val, tb):
        self.release()
