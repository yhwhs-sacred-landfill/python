#!/usr/bin/env python3

import os
import sys

print(f"{sys.argv[1]} os.isatty(0): {os.isatty(0)}", file=sys.stderr)
print(f"{sys.argv[1]} os.isatty(1): {os.isatty(1)}", file=sys.stderr)
print(f"", file=sys.stderr)


# Now run this:
# ./pipes-are-weirder-than-you-think.py 1 | ./pipes-are-weirder-than-you-think.py 2 | ./pipes-are-weirder-than-you-think.py 3

# The output order is non-deterministic... o_O

# Even if we add this: os.system('sync')
# It's still non-deterministic

# Adding sleep commands before or after we print stuff: still non-deterministic

# Closing stdout and/or stdin, before or after the print expressions: still non-deterministic

# Adding flush=True to the print commands: still non-deterministic

# Wtf is this shit? Pipes are weirder than I realized...

# Why is this?
# Idea: We know pipes create a new process via fork, and those new processes are managed by the kernel.
# So all the non-determinism of the scheduler inevitably seeps into the order in which 
# the subcommands of a pipeline finish processing their input.
# This is especially visible if the different subcommands in the pipeline are the same exact code,
# since in those cases the running time will be roughly constant, modulo the non-determinism in scheduling,
# so any such minor variations in that scheduling will case the order in which the (identical) subcommands
# finish to vary noticeably.

# Unix is freaking cool...
