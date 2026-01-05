#!/usr/bin/python3

import os, sys, re, glob
from math import log10, floor

# How I increased all of the numerical labels by 1 without clobbering
# for f in sortedls("tubes", regex='-.*\.'):
#     num = int(re.findall('[-][0-9]+[.]', f)[0][1:-1])
#     os.rename("tubes/"+f, 
#         "tubes/"+re.sub(str(num).zfill(2), str(num+1).zfill(2), f))


def sortedls(dir = ".", regex = '\([0-9]+\)'):
    keyfunc = lambda fn: int(re.findall(regex, fn)[-1][1:-1])
    return sorted(os.listdir(dir), key=keyfunc)

# Remove all the VCDPlayList.m3u files
# Do this from within a single audiobook directory
for dir in glob.glob("*"):
    if "VCDPlayList.m3u" in os.listdir(dir):
        os.remove(glob.glob("%s/*PlayList*" % dir)[0])

# Append a (0) to the filename of that one fucking thing
# Do this from within a single audiobook directory
for dir in sortedls():
    for fn in os.listdir(dir):
        if ').' not in fn:
            newname = re.sub('.mp3', ' (0).mp3', fn)
            os.rename("%s/%s" % (dir, fn), "%s/%s" % (dir, newname))
            print("%s/%s" % (dir, fn), "%s/%s" % (dir, newname))


# Do this from within a single audiobook directory
# NOTE: MAKE SURE YOU'VE APPENDED THE (0)'S FIRST!!!

i = 1
for dir in sortedls():
    oldnames = sortedls(dir)
    imax = len(glob.glob("*/*"))
    pad = floor(log10(imax)+1)
    # Uncomment this for those obnoxious multipart audiobooks
    for oldname in  [fn for fn in oldnames if 'Part 1' in fn] + \
                    [fn for fn in oldnames if 'Part 2' in fn] + \
                    [fn for fn in oldnames if 'Part 3' in fn]:
    # for oldname in oldnames:
        newname = re.sub(' ', '-', oldname).lower()
        newname = re.sub('\(unabridged\)-', '', newname)
        newname = re.sub('\(.*\)', str(i).zfill(pad), newname)
        newname = re.sub('-part-.', '', newname)
        newname = re.sub('_', '', newname)
        os.rename("%s/%s" % (dir, oldname), "%s/%s" % (dir, newname))
        print("%s/%s" % (dir, oldname), "%s/%s" % (dir, newname))
        i += 1


os.system('mv */*.mp3 .')
[os.removedirs(file) for file in os.listdir() if os.path.isdir(file)]
