#!/usr/bin/python3 -B

# Put this file in:
# $HOME/.ipython/profile_default/startup/
# and it will act like a pythonic .bashrc.

if False:
    import sys
    sys.exit(0)

import sys
failed = {}

import os, threading, itertools, warnings

if os.getuid() == 0:
    sys.exit(0)

def hostname():
    return os.popen('hostname').read().strip().lower()

def import_matplotlib():
    if os.getenv('TERM') == 'linux': return
    try:
        import matplotlib
        import matplotlib.pyplot as plt
        #alpha is setting this to agg somewhere.
        #matplotlib.use('Qt5Cairo')
        plt.ion()
        globals()['plt'] = plt
        globals()['matplotlib'] = matplotlib
    except:
        failed['matplotlib'] = sys.exc_info()

mpl = import_matplotlib # DONT CALL THIS
#import_matplotlib()

import warnings
warnings.simplefilter('ignore', FutureWarning)

def exec_code(code):
    try:
        exec(code, globals())
    except Exception as e:
        failed['pyrc'] = e

with open(__file__) as fp:
    lines = fp.read().splitlines()

import_lines = itertools.dropwhile(lambda line: '#'*8 not in line, lines)
source = '\n'.join(import_lines)
thread = threading.Thread(target=exec_code, args=(source,))
thread.daemon=True
thread.start()

sys.exit(0)


#########

# start executing here.
# keep track of the status of certain
# packages that are often not present.

if sys.version_info > (3, 11):
    warnings.simplefilter('ignore', DeprecationWarning)

#if sys.version_info < (3, 10):
#    loop = asyncio.get_event_loop()
#else:
#    loop = asyncio.new_event_loop()
#loop.call_soon_threadsafe(import_ib_insync)
#loop.run_until_complete(asyncio.sleep(0))

import os
import re
import io
import ast
import dis
import sys
import glob
import json
import math
import time
import types
import ctypes
import base64
import signal
import struct
import string
import socket
import pickle
import random
import typing
import atexit
import asyncio
import logging
import hashlib
import zipfile
import inspect
import pathlib
import argparse
import datetime
import tempfile
import operator
import warnings
import requests
import textwrap
import importlib
import functools
import itertools
import traceback
import contextlib
import collections
import dataclasses

# concurrency libraries
import threading
import subprocess
import concurrent.futures
import multiprocessing as mp
import multiprocessing.managers
import multiprocessing.sharedctypes
import multiprocessing.synchronize
import multiprocessing.shared_memory

# async libraries
import asyncio
import aiohttp
import aiofiles

from collections import deque
from collections import Counter
from collections import defaultdict

from functools import wraps
from functools import reduce
from functools import partial
from functools import lru_cache

from threading import Thread
from multiprocessing import Process
from concurrent.futures import ThreadPoolExecutor
from concurrent.futures import ProcessPoolExecutor


# brains
import numpy as np
import pandas as pd

try:
    import torch
    import torch.nn as nn
    from torch.nn import functional as F
except:
    failed['torch'] = sys.exc_info()

try:
    import jax
    import jax.numpy as jnp
    #from jax import jit, grad, vmap, pmap, curry
except:
    failed['jax'] = sys.exc_info()


## magic
from IPython.core.magic import register_line_magic
from IPython.core.magic import register_cell_magic
from IPython.core.magic import register_line_cell_magic

## clipboard handling

@register_line_cell_magic
def xc(line, cell=None):
    if cell is None:
        # called as %xc (line magic)
        data = line
    else:
        # called as %%xc (cell magic)
        data = re.sub('\n+$', '\n', cell)

    s = data.encode()

    p = subprocess.Popen(['xclip', '-selection', 'p'], stdin = subprocess.PIPE)
    p.communicate(s)

    p = subprocess.Popen(['xclip', '-selection', 'c'], stdin = subprocess.PIPE)
    p.communicate(s)


@register_line_cell_magic
def xv(line, cell=None):
    """ A version of %xc that will eval() the input before copying it to clipboard. """
    if cell is None:
        # called as %xc (line magic)
        data = eval(line)
    else:
        # called as %%xc (cell magic)
        data = eval(re.sub('\n+$', '\n', cell))

    s = str(data).encode()

    p = subprocess.Popen(['xclip', '-selection', 'p'], stdin = subprocess.PIPE)
    p.communicate(s)

    p = subprocess.Popen(['xclip', '-selection', 'c'], stdin = subprocess.PIPE)
    p.communicate(s)


@register_line_cell_magic
def ipython_profile_create():
    """
    The real config that I spent so long looking for is in:
    ~/.ipython/profile_default/ipython_config.py

    The reason I didn't find it for so long is that it didn't exist, lol.

    Had to run some dumb "generate my a config" type of command (`ipython profile create`)
    in order to generate a config file, which is now much easier to use than the previous method
    of fucking around with traitlets until I got sad.

    Woo!
    """
    if not os.path.exists(os.path.expanduser("~/.ipython/profile_default/ipython_config.py")):
        os.system("ipython profile create")


# think
try:
    import fast
    import slow
    import think
    #from think import *
except:
    failed['think'] = sys.exc_info()

# alpha
try:
    import alpha
    #from alpha import *
    pass
except:
    failed['alpha'] = sys.exc_info()

# unix
try:
    import unix
except:
    failed['unix'] = sys.exc_info()


# printing a deprecation warning, but still seems to work
# just silencing it for aesthetics.
#try:
#    import cimportlib
#    cimportlib.install()
#except:
#    failed['cimportlib'] = sys.exc_info()


# matplotlib
#import_matplotlib()

# IPython
# import IPython


## make ipython a full system shell
# TODO: figure out how to run this in a way
# where commands like cowsay work, but every
# command in PATH doesn't show up as a %cowsay
# style magic completion when we hit tab.
#
# This command is evil when imported in a background
# thread, it periodically cds to different locations
# and can cause you to delete shit from folders you
# didn't intend to.
# IPython.get_ipython().run_cell('%rehashx')


def axhline(y=0):
    import matplotlib.pyplot as plt
    plt.gca().axhline(y, linestyle='--', alpha=0.5, color='k')

def axvline(x=0):
    import matplotlib.pyplot as plt
    plt.gca().axvline(x, linestyle='--', alpha=0.5, color='k')


# logging.atexit._clear()

# matplotlib.use('Qt5Cairo')
