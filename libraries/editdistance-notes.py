#!/usr/bin/env python

import editdistance
from numpy import argmin, array

# EXAMPLES:
# editdistance.eval("abc","abd")
# editdistance.eval("abc","bcd")

def mostlike(word, wordlist):
    distances = array(list(map(lambda w: editdistance.eval(word, w), wordlist)))
    return wordlist[argmin(distances)]

word = "canaderp"
wordlist = ["cupcake", "Blanada", "Canada", "Ukraine", "America", "Candelabra"]
ans = mostlike(raw_input("Where are you from?: "), wordlist)
print("Did you mean to say " + ans + "?")
