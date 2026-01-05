#!/usr/bin/python3

import os, sys
from collections import ChainMap
from jlib import Namespace
import argparse

# This is silly, and breaks if we move it to another file
def trickylog(name, attr):
    obj = globals()[name]
    print("%s.%s: %s" % (name, attr, getattr(obj, attr)))

default_args = dict(
    user = 'jason', logfile = 'default.log', cow = False
)

parser = argparse.ArgumentParser()
parser.add_argument('-u', '--user')
parser.add_argument('--logfile')
parser.add_argument('--cow', action='store_true')
cmdline = parser.parse_args()

trickylog('cmdline', 'user')
trickylog('cmdline', 'logfile')
trickylog('cmdline', 'cow')
print()

cmdline_args = {k:v for k,v in vars(cmdline).items() if v}

args = Namespace(ChainMap(cmdline_args, default_args))
trickylog('args', 'user')
trickylog('args', 'logfile')
trickylog('args', 'cow')


