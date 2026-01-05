import os
import sys
import time
import threading
import traceback

dirs = set()
dirs.add(os.getcwd())

old_chdir = os.chdir
def new_chdir(d):
    frame = sys._getframe(1)
    filename = frame.f_code.co_filename
    funcname = frame.f_code.co_name
    print(f"os.chdir({d}) called by function {funcname} in {filename!r}")
    old_chdir(d)

os.chdir = new_chdir

for n in range(1000000):
    dir = os.getcwd()
    #ts1 = threading.enumerate()
    if dir not in dirs:
        dirs.add(dir)
        #ts2 = threading.enumerate()
        #__import__('IPython').embed()
        #print(dir)
    #time.sleep(.001)
