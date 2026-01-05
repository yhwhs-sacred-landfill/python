#!/usr/bin/env python3

import os, sys
from functools import reduce

def isInstalled(program):
    """Checks to see if we have a program. Like "which" on Linux"""
    return program in reduce( list.__add__, [os.listdir(dir) for dir in os.getenv('PATH').split(':')] )

def installModule(module):
    """If we have pip, use it to install module."""
    PYTHON_VERSION = str(sys.version_info[0])
    pip = 'pip' + PYTHON_VERSION
    if isInstalled(pip):
        os.system('sudo ' + pip + ' install ' + module)
    else:
        print('Download pip first.')
        exit(1)

def getIfNeeded(module):
    try:
        exec('import ' + module)    # Check for module
    except ImportError:
        canihaz = input("I can't find " + module + ". Can I install it? [y/N]: ")
        if canihaz[0] in 'yY':
            installModule(module)
        else:
            exit(1)

Modules = ['wget','bs4']
for module in Modules:
    getIfNeeded(module)
    exec('import ' + module)

print('Downloading files')
wget.download('http://25.media.tumblr.com/e8aec4e33b6d20da0e1d79fee6e7e182/tumblr_mfdmd2d3bX1ql4d0oo1_500.jpg')
print('\nDone')
