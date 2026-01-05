#!/usr/bin/env python3

__all__ = [
    'Tracer',
    'Timing',
    'Names',
]

import re
import sys
import time

class Tracer:

    def __init__(self, pattern='.*'):
        self.space = ''
        self.pattern = pattern

    def format_return_value(self, arg):
        try:
            if len(arg) > 10:
                return f"({type(arg).__name__} of length {len(arg)})"
            else:
                return arg
        except:
            return arg

    def __call__(self, frame, event, arg=None):

        if event not in {'return', 'call'}:
            return self

        code = frame.f_code
        locals = frame.f_locals
        varnames = code.co_varnames
        func_name = code.co_name
        line_no = frame.f_lineno
        filename = code.co_filename

        if event == 'return':
            retval = self.format_return_value(arg)
            line = f"{self.space}return {retval} from {func_name} at {filename}:{line_no}"
            self.space = self.space[:-1]

        if event == 'call':
            varlist = ', '.join(varnames)
            line = f"{self.space}call {func_name}({varlist}) in {filename}:{line_no}"
            self.space += ' '

        if re.search(self.pattern, line):
            print(line)

        return self

    def on(self):
        sys.settrace(self)

    def off(self):
        sys.settrace(None)

    def __enter__(self):
        self.on()

    def __exit__(self, exc_type, exc_value, tb):
        self.off()


class Timing:

    def __init__(self, prefix=None):
        self.prefix = f"{prefix}: " if prefix else ""

    def __enter__(self):
        self.start = time.time()

    def __exit__(self, exc_type, exc_value, tb):
        if exc_type is not None:
            raise
        self.end = time.time()
        self.total = self.end-self.start
        print(self)
        return self.total

    def __repr__(self):
        try:
            return f"{self.prefix}{self.total} seconds"
        except:
            return f"timing()"


class Tee:
    def __init__(self, name, mode):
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


class Names:

    """ a context manager that allows referring to the
        keywords it receives in __init__ as unbound names.
    """

    def __init__(self, stacklevel=1, **kwargs):
        self.namespace = {k:v for k,v in kwargs.items()}
        self.stacklevel = stacklevel

    def __enter__(self):
        self.saved = {}
        self.restore = {}
        frame = sys._getframe(self.stacklevel)
        for name, obj in self.namespace.items():
            if name in frame.f_globals:
                self.saved[name] = frame.f_globals[name]
                self.restore[name] = True
            else:
                self.restore[name] = False
            frame.f_globals[name] = obj
        self._frame = frame
        return None

    def __exit__(self, a, b, c):
        frame = self._frame
        for name, obj in self.namespace.items():
            if self.restore[name]:
                frame.f_globals[name] = self.saved[name]
            else:
                del frame.f_globals[name]


