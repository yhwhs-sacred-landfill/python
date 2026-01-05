#!/usr/bin/python3

import os, sys, re, glob, imp, types

class Module: pass

class Importer:

    _namespace = {}
    @classmethod
    def set_namespace(cls, ns):
        cls._namespace = ns

    paths = {}

    def find_module(self, fullname, path = None):
        for dir in sys.path:
            files = os.listdir(dir if dir else os.curdir)
            regex = '^{0}(?:[.]py|)$'.format(fullname)
            matches = re.findall(regex, '\n'.join(os.listdir()), re.M)
            if matches: break
        else:
            return None
        self.paths[fullname] = os.path.join(dir, matches[0])
        return self

    def load_module(self, fullname):
        if fullname in sys.modules:
            return sys.modules[fullname]
        mod = Module()
        mod.__name__   = fullname
        mod.__dict__   = self._namespace
        mod.__loader__ = self
        mod.__file__   = self.paths[fullname]
        mod.__path__   = [mod.__file__]
        mod.__source__ = open(mod.__file__, 'r').read()
        exec(mod.__source__, mod.__dict__)
        sys.modules[fullname] = mod
        return mod

sys.meta_path = [Importer()] + sys.meta_path

Importer.set_namespace({'name' : "Yo mama"})

import import_hooks_child as child
child.boop()
print("child.name  = %s" % child.name)
print("child.myvar = %s" % child.myvar)

