#!/usr/bin/env python3

import os
import datetime
import mimetypes

class Stat:

    """
        A simple wrapper for the stat system call, with some extra features.

        Takes a path, and makes an object that tells you about it.
    """

    def __init__(self, path):

        self.path = path

        self.stat = os.stat(path)

        self.accessed = self._to_datetime(self.stat.st_atime)
        self.changed = self._to_datetime(self.stat.st_ctime)
        self.modified = self._to_datetime(self.stat.st_mtime)

        self.mode = self.stat.st_mode
        self.inode = self.stat.st_ino
        self.dev = self.stat.st_dev
        self.nlink = self.stat.st_nlink
        self.uid = self.stat.st_uid
        self.gid = self.stat.st_gid
        self.bytes = self.stat.st_size

        self.mimetype, self.encoding = mimetypes.guess_type(self.path)

        self.basename = os.path.basename(path)
        self.dirname = os.path.dirname(path)
        _, ext = os.path.splitext(path)
        self.ext = ext.lower()

        self._isokwargs = dict(sep='-', timespec='seconds')

    def size(self, unit='mb'):

        if isinstance(unit, str):
            unit = unit.lower()
            if   unit in {'g', 'gb'}:
                unit = 'G'
            elif unit in {'m', 'mb'}:
                unit = 'M'
            elif unit in {'k', 'kb'}:
                unit = 'K'
            else:
                unit = 'B'

        power = self._size_unit_powers[unit]
        size_in_bytes = self.bytes
        size_in_units = size_in_bytes/(1024**power)
        formatted_size = f"{size_in_units:.2f}{unit}"
        return formatted_size

    def _to_datetime(self, timestamp):
        return datetime.datetime.fromtimestamp(timestamp)

    def __repr__(self):
        cls_name = self.__class__.__name__
        accessed = self.accessed.isoformat(**self._isokwargs)
        modified = self.modified.isoformat(**self._isokwargs)
        changed  = self.changed.isoformat(**self._isokwargs)
        indent = ' '*2
        return (
            f"{cls_name}("
            f"\n{indent}path = {path},"
            f"\n{indent}accessed = {accessed},"
            f"\n{indent}modified = {modified},"
            f"\n{indent}changed = {changed},"
            f"\n)"
        )

    def open(self):
        os.system(f"xdg-open {self.path}")

    a = property(lambda self: self.accessed)
    c = property(lambda self: self.changed)
    m = property(lambda self: self.modified)

    _size_unit_powers = dict(
       B = 0,
       K = 1,
       M = 2,
       G = 3,
    )

