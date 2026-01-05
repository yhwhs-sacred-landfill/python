#!/usr/bin/env python2

# Pickles and Shelves
# Preserving complex pieces of data (like lists and dictionaries).

############################################

# Note: This works the same with "import cPickle as pickle"
# cPickle is written in C. It can be up to 1000 times faster than pickle.

# Open a python session and do this.

import pickle
import numpy as np

bigarray = np.random.normal(loc=0, scale=5, size=100)
pickle.dump(bigarray, open('arrayfile','w'))

# Then close the python session and do this.

import pickle
bigarray = pickle.load(open('arrayfile'))


############################################

import cPickle, shelve

print "Pickling lists."
variety = ["sweet", "hot", "dill"]
shape = ["whole", "spear", "chip"]
pickle_file = open("pickles.dat", "w")
cPickle.dump(variety, pickle_file)
cPickle.dump(shape, pickle_file)
pickle_file.close()

pickle_file = open("pickles.dat", "r")
variety = cPickle.load(pickle_file)
shape = cPickle.load(pickle_file)
print variety, "\n", shape, "\n"
pickle_file.close()

# Shelving lists. Similar to pickling, but format is different.
print "\n", "Shelving lists."
pickles = shelve.open("pickles_more.dat")
pickles["variety"] = ["sweet", "hot", "dill"]
pickles["shape"] =  ["whole", "spear", "chip"]

pickles.sync()

for key in pickles.keys():
    print key, "-", pickles[key]
pickles.close()
