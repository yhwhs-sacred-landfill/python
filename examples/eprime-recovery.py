#!/usr/bin/python3

# Tried to make an E-Prime file recovery tool.
# It would have worked, but either NTFS or E-Prime itself
# over-wrote the end of every single fucking .es2 file...

# Shell one-liner to check that we're only looking where we want to
# for offset in $(cat sda3-offsets); do 
#    sudo hexdump -Cv -s 0x"$offset" /dev/sda3 | head -n 1; 
# done


import re

experiments = []

fp = open('sda3-offsets', 'r')
offsets = [int(line.strip(), 16) for line in fp.readlines()]
fp.close()

drive = open('/dev/sda3', 'rb')

for offset in offsets:
    drive.seek(offset-23)
    buf = drive.read(10*1024**2)

    print("Search beginning at:\n" + str(buf[0:30]))

    found = re.findall(b'^.*?</Experiment>', buf)
    if len(found) > 0:
        experiment = found[0]
        print("[+] Found experiment! Length is %s" % len(experiment))
        experiments.append(experiment)

drive.close()

