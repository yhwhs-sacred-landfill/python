#!/usr/bin/env python3

"""
    Moral of the fork/thread debacle:

    computing only scales unix style

    1. exec over import
    2. pipes define types
    3. locks dont compose
"""

import os
import inspect
import pathlib
import textwrap
import tempfile
import builtins
import subprocess
import contextlib
import dill as pickle

def code_to_skeleton(code):
    return {k:getattr(code, k) for k in dir(code) if k.startswith('co_')}

def function_to_skeleton(func):
    return {
        '__name__': func.__name__,
        '__qualname__': func.__qualname__,
        '__code__': code_to_skeleton(func.__code__),
        '__defaults__': func.__defaults__,
        '__kwdefaults__': func.__kwdefaults__,
    }

def spawn(func, *args, **kwds):

    dct = {
        'func': function_to_skeleton(func),
        'args': args,
        'kwds': kwds,
    }

    mainsrc = textwrap.dedent("""
    import io
    import sys
    import traceback
    import dill as pickle

    def skeleton_to_code(skel):
        def empty(): pass
        code = empty.__code__
        code = code.replace(**skel)
        return code

    def skeleton_to_function(skel):
        def empty(): pass
        for key, value in skel.items():
            if key == '__code__':
                value = skeleton_to_code(value)
            setattr(empty, key, value)
        return empty

    def save_exc_info():
        et, ev, tb = sys.exc_info()
        buf = io.StringIO()
        traceback.print_tb(tb, file=buf)
        buf.seek(0)
        return (et, ev, buf.read())

    if __name__ == '__main__':

        with open('{fifo}', 'rb') as fp:
            dct = pickle.load(fp)

        func = skeleton_to_function(dct['func'])
        args = dct['args']
        kwds = dct['kwds']

        try:
            retn = ('result', func(*args, **kwds))
        except BaseException as exc:
            retn = ('exception', save_exc_info())

        with open('/dev/stdout', 'wb') as fp:
            pickle.dump(retn, fp)
    """)
    tmp = tempfile.mkdtemp()
    fifo = f"{tmp}/fifo"
    os.mkfifo(fifo)

    p = subprocess.Popen("python /dev/stdin", shell=True, stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    p.stdin.write(mainsrc.format(fifo=fifo).encode())
    p.stdin.flush()
    p.stdin.close()

    fp = open(fifo, 'wb')
    fp.write(pickle.dumps(dct))
    fp.close()

    os.remove(fifo)
    os.rmdir(tmp)

    rtype, result = pickle.loads(p.stdout.read())
    if rtype == 'result':
        return result
    elif rtype == 'exception':
        et, ev, tb = result
        print(tb)
        raise ev from None
    else:
        raise RuntimeError("Bug in spawn")
