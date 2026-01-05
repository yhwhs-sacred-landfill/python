#!/usr/bin/env python3

import os
import sys
import code
import signal
import logging
logger = logging.getLogger(__name__)

import rlcompleter
import readline
readline.parse_and_bind("tab: complete")


source1 = """
def foo(x):
    return x**2

"""

source2 = """
def foo(base):
    def bar(pow):
        return base**pow
    return bar

"""

sources = [source1, source2]

class Interpreter(code.InteractiveConsole):
    pass

def banner(string):
    banner_thickness = 1
    char = '*'
    side = char * banner_thickness
    maxlen = max(len(line) for line in string.splitlines())
    banner_width = 80 # or maxlen
    new_lines = []
    start_line = end_line = char*banner_width
    new_lines.append(start_line)
    for line in string.splitlines():
        line = line + (banner_width - 2*(banner_thickness+1) - len(line))*' '
        new_lines.append(f"{side} {line} {side}")
    new_lines.append(end_line)
    return '\n'.join(new_lines)

for source in sources:
    # TODO: use signals to navigate forward and backward
    # within this custom environment and maybe re-display
    # the banner for this "slide" on certain keypresses.
    os.system('clear')
    namespace = {}
    exec(source, namespace)
    interpreter = Interpreter(locals=namespace)
    interpreter.interact(banner=banner(source))
