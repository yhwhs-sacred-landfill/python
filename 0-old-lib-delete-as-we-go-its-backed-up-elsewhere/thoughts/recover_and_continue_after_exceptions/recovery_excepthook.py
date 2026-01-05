#!/usr/bin/env python3

import os
import re
import sys

def make_excepthook(retry_policy, continue_after=True, retry_bad_line=False):

    def excepthook(ty, exc, tb):

        lineno = tb.tb_lineno
        filename = os.path.realpath(tb.tb_frame.f_code.co_filename)
        old_source = open(filename).read()
        old_lines = old_source.splitlines()
        bad_line = old_lines[lineno-1]
        print(f"{filename}:{lineno}: Bad line: {bad_line!r}")

        try:
            retry_policy(ty, exc, tb, bad_line)
        except:
            pass

        if continue_after:
            if retry_bad_line:
                restart_on_idx = lineno-1
            else:
                restart_on_idx = lineno
            restart_on_lineno = restart_on_idx + 1
            new_lines = old_lines[restart_on_idx:]
            new_source = '\n'.join(new_lines)
            print(f"Attempting to restart on line {restart_on_lineno}: {new_lines[0]}")
            exec(new_source, globals())
            # exec(new_source, sys.modules['__main__'].__dict__)
            return

    return excepthook


def retry_policy(ty, exc, tb, line):

    if ty is NameError:
        val = ' '.join(exc.args)
        match = re.search("name '(?P<name>\w+)' is not defined", val)
        if not match:
            raise exc
        name = match.groupdict()['name']
        if name == 'cake':
            value = 69
            globals()[name] = value
            return
        else:
            raise NameError

    if ty is ModuleNotFoundError:
        return

    raise Exception

excepthook = make_excepthook(retry_policy, retry_bad_line=False)
sys.excepthook = excepthook

