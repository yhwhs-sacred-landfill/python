#!/usr/bin/env python2

import os, re
originals = os.listdir('.')

splitfiles = [ file.split(' | ') for file in originals ]

reversefiles = []
for list in splitfiles:
    reversefiles.append(list[::-1])

for pair in zip(splitfiles, reversefiles):
    if not pair[0][0] == pair[1][1]:
        print "Fuck"
    if not pair[0][1] == pair[1][0]:
        print "Fuck"

files = map( lambda x: x[0] + ' | ' + x[1], reversefiles )

for i in range(len(originals)):
    os.rename(originals[i], files[i])

for f in os.listdir('.'):
    os.rename(f, re.sub('.mp3', '', f)+'.mp3')
    os.rename(f, re.sub('Techsnap', 'TechSNAP', f))
