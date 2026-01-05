#!/usr/bin/env python3


__all__ = [
    'jsonload',
    'pickleload',
    'linesload',
    'jsondump',
    'pickledump',
    'linesdump',

    'last_modified',
    'stat',
    'tee',
]

import os
import sys
import gzip
import time
import datetime
import mimetypes


def jsonload(path):
    import json
    return json.load(open(path))


def pickleload(path, mode='rb'):
    import pickle
    return pickle.load(open(path, mode))


def linesload(path, mode='r'):
    return open(path, mode).read().splitlines()


def jsondump(obj, path, mode='w'):
    import json
    return json.dump(obj, open(path, mode))


def pickledump(obj, path, mode='wb'):
    import pickle
    return pickle.dump(obj, open(path, mode))


def linesdump(lines, path, mode='w', sep='\n'):
    with open(path, mode) as fp:
        fp.write(sep.join(lines))


class stat:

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

        self._isokwargs = dict(sep="-", timespec="seconds")

    def size(self, unit="mb"):

        if isinstance(unit, str):
            unit = unit.lower()
            if unit in {"g", "gb"}:
                unit = "G"
            elif unit in {"m", "mb"}:
                unit = "M"
            elif unit in {"k", "kb"}:
                unit = "K"
            else:
                unit = "B"

        power = self._size_unit_powers[unit]
        size_in_bytes = self.bytes
        size_in_units = size_in_bytes / (1024 ** power)
        formatted_size = f"{size_in_units:.2f}{unit}"
        return formatted_size

    def _to_datetime(self, timestamp):
        return datetime.datetime.fromtimestamp(timestamp)

    def __repr__(self):
        cls_name = self.__class__.__name__
        accessed = self.accessed.isoformat(**self._isokwargs)
        modified = self.modified.isoformat(**self._isokwargs)
        changed = self.changed.isoformat(**self._isokwargs)
        indent = " " * 2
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

    def last_modified(self):
        return last_modified(self.path)

    a = property(lambda self: self.accessed)
    c = property(lambda self: self.changed)
    m = property(lambda self: self.modified)

    _size_unit_powers = dict(B=0, K=1, M=2, G=3,)



class last_modified:

    _seconds_per_minute = 60
    _minutes_per_hour = 60
    _hours_per_day = 24
    _days_per_week = 7
    _days_per_year = 365
    _weeks_per_year = 52
    _months_per_year = 12

    _seconds_per_hour = _minutes_per_hour * _seconds_per_minute
    _seconds_per_day = _seconds_per_hour * _hours_per_day
    _seconds_per_week = _seconds_per_day * _days_per_week
    _seconds_per_year = _seconds_per_day * _days_per_year

    assert _seconds_per_year == 525_600*_seconds_per_minute # source: rent.

    def __init__(self, path):
        self.path = path

    def secs(self):
        return self.seconds_since_last_modified(self.path)

    def mins(self):
        return self.seconds_since_last_modified(self.path)/self._seconds_per_minute

    def hours(self):
        return self.seconds_since_last_modified(self.path)/self._seconds_per_hour

    def days(self):
        return self.seconds_since_last_modified(self.path)/self._seconds_per_day

    def weeks(self):
        return self.seconds_since_last_modified(self.path)/self._seconds_per_week

    def years(self):
        return self.seconds_since_last_modified(self.path)/self._seconds_per_year

    @staticmethod
    def seconds_since_last_modified(path):
        return time.time() - os.stat(path).st_mtime


class tee:

    """
        Works like open(file, mode), but copies write
        calls both to the opened file and to sys.stdout.
    """

    def __init__(self, name, mode='r'):
        self.file = open(name, mode)
        self.stdout = sys.stdout
        sys.stdout = self

    def __enter__(self):
        return self

    def __exit__(self, *args):
        sys.stdout = self.stdout
        self.file.close()

    def write(self, data):
        self.file.write(data)
        self.stdout.write(data)

    def flush(self):
        self.file.flush()

    close = __exit__

    @staticmethod
    def example():
        with tee('file.txt', 'w') as ofp:
            with open('/etc/hosts') as ifp:
                while (line := ifp.readline()):
                    ofp.write(line)


