#!/usr/bin/python3

import os, time, random
from multiprocessing import Process, Pipe

def play(col, s):
    print(col+s)
    return s

def banjo():
    color  = '\033[01;33m'
    while True:
        x = guitar_connection.recv()
        time.sleep(0.5)
        sound = "Der%s" % (random.randint(0, 10)*" ner")
        guitar_connection.send(play(color, sound))

def guitar():
    color = '\033[01;34m'
    while True:
        x = banjo_connection.recv()
        time.sleep(0.5)
        banjo_connection.send(play(color, x))


banjo_connection, guitar_connection = Pipe()
banjo_connection.send("Ding")
Process(target=banjo).start()
Process(target=guitar).start()
