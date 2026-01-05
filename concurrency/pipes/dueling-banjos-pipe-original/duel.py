#!/usr/bin/python3

from multiprocessing import Process, Pipe
from instruments import banjo, guitar

guitar_connection, banjo_connection = Pipe()
b = Process(target=banjo, args=(guitar_connection,))
g = Process(target=guitar, args=(banjo_connection,))
[p.start() for p in [b, g]]

banjo_connection.send("Ding")

# while any([p.is_alive() for p in (b, g)]): pass
# print("They both died...")

