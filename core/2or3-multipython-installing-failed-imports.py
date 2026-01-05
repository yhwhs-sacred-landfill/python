#!/usr/bin/env python2

import os, sys

def getInput(string):
    try:
        out = raw_input(string)
    except NameError:
        out = input(string)
    return out

def isInstalled(program):
    """Checks to see if we have a program. Like "which" on Linux"""
    try:
        out = program in reduce( list.__add__, [os.listdir(dir) for dir in os.getenv('PATH').split(':')] )
    except NameError:
        import functools
        out = program in functools.reduce( list.__add__, [os.listdir(dir) for dir in os.getenv('PATH').split(':')] )
    return out

def installModule(module):
    """If we have pip, use it to install module."""
    PYTHON_VERSION = str(sys.version_info[0])
    pip_with_suffix = 'pip' + PYTHON_VERSION
    if isInstalled(pip_with_suffix):
        os.system('sudo ' + pip_with_suffix + ' install ' + module)
    elif isInstalled('pip'):
        os.system('sudo pip install ' + module)
    else:
        print('Download pip first.')

def getIfNeeded(module):
    try:
        exec('import ' + module)    # This import is local. It's just to check for the module.
    except ImportError:
        canihaz = getInput("I can't find " + module + ". Can I install it? [y/N]: ")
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
