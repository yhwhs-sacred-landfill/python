#!/usr/bin/python3

# To set a breakpoint, just paste the following line 
# in the source code at your desired breakpoint
import pdb; pdb.set_trace()

# Or, to run a python program under pdb, enter this in a terminal.
# python -m pdb ./progname

# PDB commands:
# h(elp)        Show a help menu
# b(reak)       Set a breakpoint
# w(here)       Print a stacktrace
# s(tep)        Continue (stops inside called functions)
# n(ext)        Continue (doesn't stop in called functions)
# r(eturn)      Continue execution until the current function returns
# l(ist)        List code. Optionally takes 1 or 2 args
# a(rgs)        Print the argument list of the current function.
# p expression  Evaluate the expression and print its value.
# q(uit)        GTFO
