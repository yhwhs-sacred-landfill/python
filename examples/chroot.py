#!/usr/bin/python3

import os, re
from functools import reduce

# Enter the chroot
new_root = '/run/media/jason/LFS'
os.chdir(new_root)
os.chroot(new_root)

# Figure out which distro we're in
if os.path.exists('/etc/pacman.d'):
    DISTRO='arch'
elif os.path.exists('/etc/portage'):
    DISTRO='gentoo'
elif os.path.exists('/etc/linuxmint'):
    DISTRO='mint'
elif os.path.exists('/etc/lfs-release'):
    DISTRO='lfs'

print("Distro: " + DISTRO)

# Get installed programs functionally!
# def flatten(listoflists):
#     return reduce(list.__add__, listoflists)
# progs = flatten([ os.listdir(dir) for dir in path ])

# Get installed programs procedurally
progs = []
for dir in ['/bin', '/sbin', '/usr/bin','/usr/sbin']:
    progs += os.listdir(dir)

exit(0)

