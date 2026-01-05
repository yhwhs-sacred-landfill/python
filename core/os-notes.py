#!/usr/bin/env python2

import os

# Renaming files
for filename in os.listdir("."):
	if filename.startswith("cheese_"):
	os.rename(filename, filename[7:])

# Writing text files
filename = "/home/jason/Desktop/file.txt"
text_file = open(filename, "w")

for line in range(0,10):
    text_file.write("All work and no play makes Jack a dull boy.\n")

text_file.close()

text_file = open(filename, "r")
print text_file.read()
text_file.close()

# If file exists, delete it
if os.path.isfile(filename):
    os.remove(filename)
else:
    print("Error: %s file not found" % filename)

# Making and removing directories
os.makedirs("test/multiple/levels")

fp = open("test/multiple/levels/file", "w")
fp.write("inspector praline")
fp.close()

# remove the file
os.remove("test/multiple/levels/file")

# and all empty directories above it
os.removedirs("test/multiple/levels")
