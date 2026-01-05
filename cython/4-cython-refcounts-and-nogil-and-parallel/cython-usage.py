#!/usr/bin/env python3

from Cython.Build import Cythonize
Cythonize.main(['-i', 'refcount.pyx'])

import refcount
refcount.main()
