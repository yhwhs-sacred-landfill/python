#!/usr/bin/python3

# Capturing "raw" (uncooked) keyboard input!!!
# Using this offers SO many new possibilities!

import sys
import tty

saved_config = tty.tcgetattr(0)
tty.setcbreak(sys.stdin)

char = None
while (char != 'x'):
    char = sys.stdin.read(1)
    print(char)

tty.tcsetattr(0, tty.TCSADRAIN, saved_config)
