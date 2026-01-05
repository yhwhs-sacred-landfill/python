#!/usr/bin/python3

import time, random

whi = '\033[00m'
yel = '\033[01;33m'
blu = '\033[01;34m'


class Instrument(object):

    def __init__(self, color, innovative = False):
        self.color = color
        self.innovative = innovative

    def play(self, other):
        while True:
            sound = other.recv()
            time.sleep(0.1)
            if self.innovative:
                sound = "Der%s" % (random.randint(0, 10)*" ner")
            print(self.color + sound + whi)
            other.send(sound)


def banjo(other):
    b = Instrument(yel, innovative = True)
    b.play(other)

def guitar(other):
    g = Instrument(blu, innovative = False)
    g.play(other)

