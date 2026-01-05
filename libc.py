#!/usr/bin/env python3

"""
    libc with tab completion.

    each function's docstring is its man page,
    and its repr is its function signature.
"""

import os
import re
import sys
import glob
import ctypes


class Symbol:

    """
    Symbol types
    ============
    If lowercase, the symbol is usually local.
    If uppercase, the symbol is global (external).
    There are however a few lowercase symbols that are
    shown for special global symbols (u, v and w).
    
    T, t: The symbol is in the text (code) section.
    
    W, w: Weak symbol that has not been specifically tagged as a weak object symbol.
    
    B, b: The symbol is in the .bss (uninitialized data) section.
    
    R, r: The symbol is in a read only data section.
    
    D, d: The symbol is in the .data (initialized data) section.
    
    i: For ELF format files this indicates that the symbol is an indirect function.
    This is a GNU extension to the standard set of ELF symbol types.
    It indicates a symbol which if referenced by a relocation does not evaluate
    to its address, but instead must be invoked at runtime. The runtime execution
    will then return the value to be used in the relocation.
    """

    def __init__(self, addr, type, name):
        self.addr = addr
        self.type = type
        self.name = name

    def __repr__(self):
        cls_name = self.__class__.__name__
        return f"{cls_name}({self.addr} {self.type} {self.name})"


class c_function:

    """
        A C function with an accompanying man page.
    """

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



class Library(ctypes.CDLL):

    """
        A C Library.

        With tab completion and man pages.
    """

    SYMBOL_TYPES = 'tTWbrdi'
    # run: nm /usr/lib/libc.so.6  | cut -f2 -d' ' | sort | uniq -c | sort -n
    # to see the frequencies of symbol types in libc

    def __init__(self, name, symbol_types=SYMBOL_TYPES, **kwds):
        self._path = self._find_library_path(name)
        self._symbol_types = symbol_types
        name = os.path.basename(self._path)
        super().__init__(name, **kwds)
        self._symbols = {}
        self._populate_symbols()

    def __getattr__(self, name):
        try:
            attr = super().__getattr__(name)
        except:
            try:
                attr = self.__dict__[name]
            except:
                raise AttributeError(name) from None

        if callable(attr):
            attr = c_function(attr, name)
        setattr(self, name, attr)
        return attr

    def _find_library_path(self, basename):
        methods = (
            self._try_to_find_library_using_default_path,
            self._try_to_find_library_using_ld_so_cache,
        )
        for method in methods:
            if (pathname := method(basename)):
                return pathname
        raise FileNotFoundError(basename)

    def _try_to_find_library_using_default_path(self, basename):
        for dirname in ('/lib', '/usr/lib', '/usr/local/lib'):
            pathname = os.path.join(dirname, basename)
            if os.path.exists(pathname):
                return os.path.realpath(pathname)
            matches = glob.glob(f"{pathname}.so.*")
            if len(matches) > 0:
                return sorted(matches, key=len, reverse=True)[0]
        return None

    def _try_to_find_library_using_ld_so_cache(self, basename):
        pathnames = sorted(set(open("/etc/ld.so.cache", 'rb').read().split(b"\x00")))
        for pn in pathnames:
            pn = pathname.decode()
            dn, bn = os.path.split(pn)
            if bn == basename and os.path.exists(pn):
                return pn
        return None

    def _populate_symbols(self):
        lines = []
        lines += os.popen(f"nm {self._path!r} 2>/dev/null").read().splitlines()
        lines += os.popen(f"nm -D {self._path!r} 2>/dev/null").read().splitlines()
        for line in lines:
            try:
                addr, type, name = line.split()
                symbol = Symbol(addr, type, name)
                if self._is_valid_symbol(name, type):
                    self._symbols[name] = symbol
                elif '@' in name:
                    i = name.find('@')
                    name = name[:i]
                    if self._is_valid_symbol(name, type):
                        self._symbols[name] = symbol
            except:
                pass
        self._symbol_names = sorted(self._symbols.keys())
        return self._symbol_names

    def __dir__(self):
        return self._symbol_names

    def _is_valid_symbol(self, name, type):
        a = type in self._symbol_types
        b = re.match("^\w+$", name)
        c = not name.startswith('_')
        return a and b and c



libc = Library("libc")
libm = Library("libm.so.6")
libpthread = Library("libpthread.so.0")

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

