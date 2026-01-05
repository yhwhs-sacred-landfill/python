#!/usr/bin/python3

import os, sys, re, glob
import importlib
import importlib.util
import importlib.abc    # the new one

# spec = importlib.util.find_spec('os')
# file = importlib.util.find_spec('os').origin

def getpath(nm):
    return importlib.machinery.PathFinder().find_module(nm).get_filename()

class Importer(importlib.abc.MetaPathFinder):

    # find_module = imp.find_module
    def find_module(self, fullname, path=None):
        return self

    def load_module(self, fullname):
        if fullname in sys.modules:
            return sys.modules[fullname]
        mod = importlib.types.ModuleType(fullname)
        sourcefile  = getpath(fullname)
        print(sourcefile)
        source = open(sourcefile, 'r').read()
        exec("name = 'yo mama!'", mod.__dict__)
        exec(source, mod.__dict__)
        sys.modules[fullname] = mod
        return mod

importer = Importer()
sys.meta_path = [importer] + sys.meta_path

import import_hooks_child as child
child.boop()
print("child.name   = %s" % child.name)
print("child.myvar  = %s" % child.myvar)

