#!/usr/bin/python3

import time
import random
from multiprocessing import Process, Pipe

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

guitar_connection, banjo_connection = Pipe()
b = Process(target=banjo, args=(guitar_connection,))
g = Process(target=guitar, args=(banjo_connection,))
[p.start() for p in [b, g]]

banjo_connection.send("Ding")

# while any([p.is_alive() for p in (b, g)]): pass
# print("They both died...")

