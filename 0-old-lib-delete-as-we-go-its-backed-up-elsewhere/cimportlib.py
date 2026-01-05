#!/usr/bin/env python3

__all__ = [
    'cython_compile',
    'cython_import',
    'import_module',
    'CythonImporter',
]

import os
import re
import sys
import glob
import shutil
import importlib
import setuptools
import numpy as np
import Cython.Build


def cython_compile(
    path,
    build_dir='/tmp/build_cython',
    build_args=None,
):

    pathname = os.path.realpath(path)
    basename = os.path.basename(pathname)
    dirname = os.path.dirname(pathname)
    modname = re.sub('[.]pyx$', '', basename)

    build_args = build_args or {}

    extensions = [
        setuptools.Extension(
            modname,
            sources=[path],
            include_dirs=[np.get_include()],
            define_macros=[("NPY_NO_DEPRECATED_API", "NPY_1_7_API_VERSION")],
            **build_args,
        ),
    ]

    setup = setuptools.setup(
        script_name='setup.py',
        script_args=['build_ext', '--build-lib', build_dir, '--build-temp', build_dir],
        name=modname,
        ext_modules=Cython.Build.cythonize(
            extensions,
            build_dir=build_dir,
            language_level=3,
        ),
    )

    sonames = glob.glob(f"{build_dir}/{modname}*.so")
    assert len(sonames) == 1
    shutil.copy(sonames[0], dirname)


def cython_import(modname, always_recompile=False, build_args=None):

    if always_recompile:
        cython_compile(f"{modname}.pyx", build_args=build_args)
        module = importlib.import_module(modname)
    else:
        try:
            module = importlib.import_module(modname)
        except ModuleNotFoundError:
            module = cython_import(modname, always_recompile=True)
    return module


class CythonImporter:

    SO_EXT_GLOB = 'cpython-*.so'

    def __init__(self, always_delete=True, always_recompile=True, verbose=False, build_args=None):
        self.always_recompile = always_recompile
        self.always_delete = always_delete
        self.verbose = verbose
        self.build_args = build_args

    def find_spec(self, fullname, path=None, target=None):

        if path is not None:
            return

        for dirname in sys.path:
            pathname = os.path.join(os.path.realpath(dirname), f"{fullname}.pyx")
            if os.path.exists(pathname):
                origin = pathname
                break
        else:
            return None

        spec = importlib.machinery.ModuleSpec(
            name=fullname,
            loader=self,
            origin=origin,
            loader_state=None,
            is_package=None,
        )
        if self.verbose:
            print(f"find_spec: Created module spec", spec)
        return spec

    find_module = find_spec

    def create_module(self, spec):
        """ return None to use the default module creation semantics. """
        module = cython_import(
            spec.name,
            always_recompile=self.always_recompile,
            build_args=self.build_args,
        )
        if self.verbose:
            print(f"create_module: Created module", module)
        if self.always_delete:
            self.delete_so_file(module)
        module.__file__ = module.__spec__.origin
        return module

    def exec_module(self, module):
        sys.modules[module.__name__] = module

    def delete_so_file(self, module):
        sopath = module.__spec__.origin
        soname = os.path.basename(sopath)
        if re.match(f'^{module.__name__}[.]cpython-.*[.]so$', soname) \
        and os.path.exists(sopath):
            if self.verbose:
                print(f"Removing {sopath}")
            os.remove(sopath)

    def install(self, index=None):
        if _status['installed']:
            return
        if index is None:
            index = len(sys.meta_path)
        sys.meta_path.insert(index, self)
        _status['installed'] = True

import_module = cython_import

_status = {
    'installed': False,
}

def install(build_args=None, **kwds):
    cython_importer = CythonImporter(build_args=build_args, **kwds)
    cython_importer.install()
