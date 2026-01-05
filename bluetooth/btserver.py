#!/usr/bin/env python3

"""
btserver.py

A simple Python script to receive messages
from a client over Bluetooth using sockets.
"""

import os
import socket

# local machine's bluetooth mac address
hostmac = os.popen("hciconfig | grep -Po '(?<=BD Address: )\S+'").read().strip()
# hostmac = ''

# 3 is an arbitrary choice, but must match the port used by the client.
port = 4
backlog = 1
size = 1024
s = socket.socket(socket.AF_BLUETOOTH, socket.SOCK_STREAM, socket.BTPROTO_RFCOMM)
s.bind((hostmac, port))
s.listen(backlog)
try:
    client, address = s.accept()
    while True:
        data = client.recv(size)
        if data:
            print(data)
            client.send(data)
except:	
    print("Closing socket")	
    client.close()
    s.close()
