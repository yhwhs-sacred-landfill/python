#!/usr/bin/env python3

import os
import re
import sys
import pdb
import inspect
import textwrap
import importlib

class Breakpoint(str):

    def __new__(cls, *args):

        if len(args) == 1 and isinstance(arg := args[0], cls):
            return arg
        elif len(args) == 1 and isinstance(arg := args[0], tuple):
            return cls(arg)
        elif len(args) == 1 and isinstance(arg := args[0], str):
            pathname, linenum = cls.string_to_breakspec(arg)
        elif len(args) == 1:
            pathname, linenum = cls.object_to_breakspec(args[0])
        elif len(args) == 2:
            pathname, linenum = args
        else:
            raise TypeError(args)

        if not os.path.exists(pathname):
            raise FileNotFoundError(pathname)

        try:    linenum = int(linenum)
        except: raise TypeError(linenum)

        self = str.__new__(cls, f"{pathname}:{linenum}")
        self.pathname = pathname
        self.linenum = linenum
        return self

    def __iter__(self):
        return iter([self.pathname, self.linenum])

    @classmethod
    def string_filename_colon_linenum_to_breakspec(cls, s):
        match = re.match("^([^:]+):(\d+)$", s)
        pathname, linenum = match.groups()
        return pathname, linenum

    @classmethod
    def string_filename_to_breakspec(cls, s):
        match = re.match("^([^:]+)$", s)
        pathname, = match.groups()
        assert os.path.exists(pathname)
        return pathname, 0

    @classmethod
    def object_to_breakspec(cls, obj):
        pathname = inspect.getfile(obj)
        _, linenum = inspect.getsourcelines(obj)
        return pathname, linenum

    @classmethod
    def string_code_to_breakspec(cls, s):
        obj = cls.string_to_object(s)
        return cls.object_to_breakspec(obj)

    @classmethod
    def string_to_breakspec(cls, s):
        try:
            return cls.string_filename_colon_linenum_to_breakspec(s)
        except:
            pass

        try:
            return cls.string_filename_to_breakspec(s)
        except:
            pass

        try:
            return cls.string_code_to_breakspec(s)
        except:
            pass

        raise ValueError(s)

    @classmethod
    def string_to_object(cls, s):
        try:
            return eval(s)
        except:
            pass
        try:
            return importlib.import_module(s)
        except:
            pass

        raise ValueError(s)


def debug(runspec, breakspec):
    import subprocess
    bp = Breakpoint(breakspec)
    if not os.path.exists(runspec):
        code = textwrap.dedent(runspec)
        tmppath = '/tmp/code.py'
        with open(tmppath, 'w') as fp:
            fp.write(code)
        runspec = tmppath
    subprocess.run(['python', '-m', 'pdb', '-c', f"break {bp}", runspec])


def examples():
    Breakpoint('pandas')
    Breakpoint('pd')
    Breakpoint(pd)
    Breakpoint(pd.read_csv)
    Breakpoint('pd.read_csv')

    code = """
    import alpha
    alpha.load_daily('TTT')
    """
    debug(code, Breakpoint(inspect.getfile(pd.read_csv), 602))

