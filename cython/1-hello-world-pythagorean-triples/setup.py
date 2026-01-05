#!/usr/bin/env python3

# build with `python setup.py build_ext --inplace`

from distutils.core import setup
from Cython.Build import cythonize
 
setup(
    ext_modules = cythonize("cython_module.pyx")
)
