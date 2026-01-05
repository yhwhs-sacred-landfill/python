#!/usr/bin/python3

# 1. Run foremost
# 2. Copy files into a directory called "check"
# 3. This script lets us either recover or overwrite the found files.
# 4. Unfortunately, foremost finds things that have *not* been deleted,
#    so be *very* careful when using this, since you can delete stuff
#    you meant to keep.

import os, sys, re, glob

def convert_size(size):
    if '_B'  in size:   size = int(size.split('_')[0])
    elif '_KB' in size: size = int(size.split('_')[0]) * (1024 ** 1)
    elif '_MB' in size: size = int(size.split('_')[0]) * (1024 ** 2)
    elif '_GB' in size: size = int(size.split('_')[0]) * (1024 ** 3)
    return size

files = os.listdir('check')

audit = open('audit.txt', 'r').read()
audit = re.sub('[:\t]', ' ', audit)
audit = re.sub('[ ]+', ' ', audit)
audit = re.sub(' \(.*', '', audit)
audit = re.sub(' (?=B|KB|MB|GB)', '_', audit)
audit = audit.split('\n')
audit = [re.sub('^[^ ]* ', '', line) for line in audit]
audit = sorted(set(audit))
audit = [line.split(' ') for line in audit]
audit = [line for line in audit if len(line) > 2 and '_' in line[1]]
audit = [line[0:2]+[hex(int(line[2]))] for line in audit]

check = [item for item in audit if item[0] in files]

drive = open("/dev/sda5", 'rb+')

# To recover the files
for item in check:
    name = item[0]
    size = convert_size(item[1])
    loc  = item[2]
    drive.seek(int(loc, 16))
    bytes = drive.read(size)
    outfile = open(name, 'wb+')
    outfile.write(bytes)
    outfile.close()

# To overwrite the files
for item in check:
    print("Overwriting file: %s" % item[0])
    size = convert_size(item[1])
    loc  = item[2]
    drive.seek(int(loc, 16))
    drive.write(b'\x00' * size)

drive.close()
