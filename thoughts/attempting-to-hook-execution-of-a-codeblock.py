#!/usr/bin/env python3

import os
import sys
import ast
import dis
import inspect

class namespace:

    def __init__(self, names=None):
        frame = sys._getframe(1)
        self.frame = frame
        self.code = self.frame.f_code
        self.filename = self.code.co_filename
        self.linenum = self.frame.f_lineno
        self.saved_builtins = __builtins__.__dict__.copy()
        self.saved_globals = globals().copy()
        self._preserve = {'reversed', '__builtins__', 'list', 'KeyError', 'isinstance', 'str'}
        self.names = (names or {}).copy()

    def __enter__(self):
        self._clear_namespace(globals())
        self._clear_namespace(__builtins__.__dict__)
        return self

    def _clear_namespace(self, dct):
        for k,v in list(dct.items()):
            if not k.startswith('__') and k not in self._preserve:
                dct.pop(k, None)

    def _find_code_block(self):
        filename = os.path.realpath(self.filename)
        linenum = self.linenum
        source = open(__file__).read()
        tree = ast.parse(source)
        for node in tree.body:
            print(node)
            if isinstance(node, ast.With):
                a = node.lineno
                b = node.end_lineno
                break
        else:
            raise ValueError
        lines = source.splitlines()
        return '\n'.join(lines[a:b])


    def __exit__(self, exc_type, exc_value, tb):
        """
            Yes this is necessary.
            No it's not the awful style it looks like.
            We're in this shit deep.
        """
        exec    = self.saved_builtins['exec']
        print   = self.saved_builtins['print']
        globals = self.saved_builtins['globals']
        for k,v in self.saved_builtins.items():
            try:
                exec(f"{k}=self.saved_builtins[{k!r}]")
            except:
                # print(f"Failed: {k}=self.saved_builtins[{k!r}]")
                continue
        print(exc_type, exc_value, tb)
        for k,v in list(self.saved_globals.items()):
            globals()[k] = v
        for k,v in list(self.saved_builtins.items()):
            __builtins__.__dict__[k] = v

        code = self._find_code_block()
        __import__('IPython').embed()

        return True # returning True suppresses the active exception


with namespace():
    print('start')
    print(x)
print('done')
