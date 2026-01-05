#!/usr/bin/python3

from multiprocessing import Pipe
from instruments import Instrument

yel = '\033[01;33m'
blu = '\033[01;34m'

guitar_connection, banjo_connection = Pipe()
Banjo   = Instrument(guitar_connection, yel, innovative = True)
Guitar  = Instrument(banjo_connection,  blu, innovative = False)

[p.start() for p in (Banjo, Guitar)]

banjo_connection.send("Ding")

while any([p.is_alive() for p in (Banjo, Guitar)]): pass
print("They both died...")

