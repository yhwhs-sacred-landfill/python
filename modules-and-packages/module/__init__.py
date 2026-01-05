#!/usr/bin/python3

# If a directory contains a file named __init__.py, then python
# will think of the directory as a multi-file module, or "package."

from .library import chatter
chatter(0)

from . import library
library.chatter(1)

__import__('module', level=0).library.chatter(2)

