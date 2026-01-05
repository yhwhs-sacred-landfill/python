#!/usr/bin/env python3

import os
import sys
import types
import importlib

class ScriptModule(types.ModuleType):

    def __call__(self, *args, **kwds):
        return self.main(*args, **kwds)


class ScriptImporter:

    def __init__(self, include_system_paths=False):
        self.include_system_paths = include_system_paths

    def find_spec(self, fullname, path, target=None):
        # print(fullname, path, target)
        if path is not None:
            # scripts can't be packages, so return here
            return None
        PATH = os.getenv('PATH')
        path_dirs = PATH.split(':')
        path_dirs = [os.path.realpath(p) for p in path_dirs]
        if not self.include_system_paths:
            SLASH_HOME = os.path.dirname(os.getenv('HOME'))
            path_dirs = [p for p in path_dirs if p.startswith(SLASH_HOME)]
        for dirname in path_dirs:
            pathname = os.path.join(dirname, fullname)
            if os.path.exists(pathname):
                spec = importlib.machinery.ModuleSpec(
                    fullname,
                    loader=self,
                    origin=pathname,
                )
                return spec
        else:
            return None

    def create_module(self, spec):
        return ScriptModule(spec.name)

    def exec_module(self, module):
        origin = module.__spec__.origin
        with open(origin) as fp:
            source = fp.read()
        exec(source, module.__dict__)
        module.__file__ = origin
        return

def install(**kwds):
    importer = ScriptImporter(**kwds)
    sys.meta_path.append(importer)


