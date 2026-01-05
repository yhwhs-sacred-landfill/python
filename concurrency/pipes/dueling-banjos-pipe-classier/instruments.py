#!/usr/bin/python3

import time, random
from multiprocessing import Process

whi = '\033[00m'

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
