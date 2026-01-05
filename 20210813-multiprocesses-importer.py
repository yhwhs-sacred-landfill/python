#!/usr/bin/env python3

import os
import sys
import importlib
import multiprocess

names = [
 'os',
 're',
 'io',
 'ast',
 'dis',
 'sys',
 'glob',
 'json',
 'math',
 'time',
 'types',
 'base64',
 'signal',
 'pickle',
 'random',
 'typing',
 'atexit',
 'logging',
 'hashlib',
 'zipfile',
 'inspect',
 'pathlib',
 'warnings',
 'argparse',
 'datetime',
 'operator',
 'requests',
 'textwrap',
 'importlib',
 'functools',
 'itertools',
 'traceback',
 'contextlib',
 'collections',
 'dataclasses',
 'threading',
 'subprocess',
 'concurrent.futures',
 'multiprocessing',
 'asyncio',
 'aiohttp',
 'aiofiles',
 'numpy',
 'pandas',
 'scipy.stats',
 'tensorflow',
]

def importer(name):
    return (name, importlib.import_module(name))

#with multiprocess.Pool(os.cpu_count()) as pool:
#    modules = dict(pool.map(importer, names))

modules = dict([importer(name) for name in names])

sys.modules.update(**modules)

print(sys.modules['pandas'])

