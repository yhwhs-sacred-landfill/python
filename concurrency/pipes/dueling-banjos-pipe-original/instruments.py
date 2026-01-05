#!/usr/bin/python3

import time, random

white   = '\033[00m'
yellow  = '\033[01;33m'
blue    = '\033[01;34m'

def banjo(other):
    print("Banjo is now listening")
    while True:
        _ = other.recv()
        time.sleep(0.1)
        sound = "Der%s" % (random.randint(0, 10)*" ner")
        print(yellow + sound + white)
        other.send(sound)


def guitar(other):
    print("Guitar is now listening")
    while True:
        sound = other.recv()
        time.sleep(0.1)
        print(blue + sound + white)
        other.send(sound)
