#!/usr/bin/env python3

"""
Run this, then run sudo htop, and use htop's options for inspecting syscalls of running code.
"""

import os
import tempfile

while True:
    d = tempfile.mkdtemp()
    os.rmdir(d)
