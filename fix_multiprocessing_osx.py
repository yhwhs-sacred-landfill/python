#!/usr/bin/env python3

import site
dirname = [site.getusersitepackages()] + site.getsitepackages()
sitecustomize = f"{dirname}/sitecustomize.py"

code = """
import multiprocessing as mp
mp.set_start_method('fork')
"""

with open(sitecustomize, 'w') as fp:
    fp.write(code)
