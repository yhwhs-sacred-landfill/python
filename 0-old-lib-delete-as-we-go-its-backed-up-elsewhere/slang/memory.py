#!/usr/bin/env python3

__all__ = (
    'getpagesize',
)

def getpagesize_mmap():
    import mmap
    return mmap.PAGESIZE

def getpagesize_ctypes():
    import ctypes
    libc = ctypes.cdll.LoadLibrary('libc.so.6')
    return libc.getpagesize()

def getpagesize():
    p1 = getpagesize_mmap()
    p2 = getpagesize_ctypes()
    if p1 != p2:
        raise ValueError(f"mmap gave {p1} but ctypes gave {p2}")
    return p1
