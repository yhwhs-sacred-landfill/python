#!/usr/bin/python3

import os, sys, re, glob

# Method 1
# import pdb; pdb.set_trace()

# Method 2
# import code; code.interact(local=locals())
# This avoids you having to reimport packages
# import code; code.interact(local=dict(globals(), **locals()))

# Method 3 -> BEST!
# import IPython; IPython.embed()
# Once you're in ipython, you can use __file__ to see where you are,
# and all the other nice standard machinery.

globby = 69

def debuggy(myarg = 42):
    myarg += 1
    # import pdb; pdb.set_trace()
    # import code; code.interact(local=locals())
    import IPython; IPython.embed()
    print(myarg)
    print(globby)


debuggy()
