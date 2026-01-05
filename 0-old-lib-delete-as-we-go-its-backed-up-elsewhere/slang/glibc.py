#!/usr/bin/env python3

"""
    libc with tab completion.

    each function's docstring is its man page,
    and its repr is its function signature.
"""

import os
import re
import sys
import ctypes

library_abbrevs = {}

if sys.platform == 'linux':
    library_abbrevs['libc'] = 'libc.so.6'


class library(ctypes.CDLL):

    def __init__(self, name, **kwds):
        self.path = self._find_library_path(name)
        name = os.path.basename(self.path)
        super().__init__(name, **kwds)

        # guessed from:
        # nm /usr/lib/libc.so.6  | cut -f2 -d' ' | sort | uniq -c | sort -n
        self._symbol_types = 'tTWbrdi'

    def __getattr__(self, name):
        try:
            attr = super().__getattr__(name)
        except:
            raise AttributeError(name) from None

        if callable(attr):
            attr = c_function_with_man_page(attr, name)
        setattr(self, name, attr)
        return attr

    def _find_library_path(self, basename):
        if basename in library_abbrevs:
            basename = library_abbrevs[basename]

        for dirname in ('/lib', '/usr/lib', '/usr/local/lib'):
            path = os.path.join(dirname, basename)
            if os.path.exists(path):
                return os.path.realpath(path)
        raise FileNotFoundError(basename)

    def __dir__(self):
        try:
            return self._dir
        except:
            _dir = []
            lines = []
            lines += os.popen(f"nm {self.path!r} 2>/dev/null").read().splitlines()
            lines += os.popen(f"nm -D {self.path!r} 2>/dev/null").read().splitlines()
            for line in lines:
                try:
                    addr, type, name = line.split()
                    if self._is_valid_symbol(name, type):
                        _dir.append(name)
                    elif '@' in name:
                        i = name.find('@')
                        name = name[:i]
                        if self._is_valid_symbol(name, type):
                            _dir.append(name)
                except:
                    pass # print(line)
            self._dir = _dir
            return self._dir

    def _is_valid_symbol(self, name, type):
        a = type in self._symbol_types
        b = re.match("^\w+$", name)
        c = not name.startswith('_')
        return a and b and c


class c_function_with_man_page:

    def __init__(self, func, name):
        self.func = func
        self.name = name
        self.__name__ = name
        self.__doc__ = self._get_doc()

    def __call__(self, *args, **kwds):
        return self.func(*args, **kwds)

    def __repr__(self):
        for line in self.__doc__.splitlines():
            if re.search(f"\\b{self.name}[(]", line):
                return line.strip()
        return super().__repr__()

    def _get_doc(self):
        page = os.popen(f"man 2 {self.name!r} 2>/dev/null").read().strip()
        if not page:
            page = os.popen(f"man 3 {self.name!r} 2>/dev/null").read().strip()
        return page


libc = library("libc")
libm = library("libm.so.6")
libpthread = library("libpthread.so.0")

malloc  = libc.malloc
strstr  = libc.strstr
memcpy  = libc.memcpy
memmove = libc.memmove


__all__ = [

    # libraries
    'libc',
    'libm',
    'libpthread',

    # functions
    'malloc',
    'strstr',
    'memcpy',
    'memmove',
]

