#!/usr/bin/python3

import time
import random
from multiprocessing import Pipe, Process

whi = '\033[00m'
yel = '\033[01;33m'
blu = '\033[01;34m'

class Instrument(Process):

    def __init__(self, partner, color, innovative = False):
        super(Process, self).__init__()
        self.partner    = partner
        self.color      = color
        self.innovative = innovative

    def run(self):
        while True:
            sound = self.partner.recv()
            time.sleep(0.1)
            if self.innovative:
                sound = "Der%s" % (random.randint(0, 10)*" ner")
            print(self.color + sound + whi)
            self.partner.send(sound)


guitar_connection, banjo_connection = Pipe()
Banjo   = Instrument(guitar_connection, yel, innovative = True)
Guitar  = Instrument(banjo_connection,  blu, innovative = False)

[p.start() for p in (Banjo, Guitar)]

banjo_connection.send("Ding")

while any([p.is_alive() for p in (Banjo, Guitar)]): pass
print("They both died...")

