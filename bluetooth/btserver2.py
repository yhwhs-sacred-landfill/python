#!/usr/bin/env python3

"""
A simple Python script to receive messages
from a client over Bluetooth using PyBluez.
"""

import os
import bluetooth

hostmac = os.popen("hciconfig | grep -Po '(?<=BD Address: )\S+'").read().strip()
port = 4
backlog = 1
size = 1024
s = bluetooth.BluetoothSocket(bluetooth.RFCOMM)
s.bind((hostmac, port))
s.listen(backlog)
try:
    client, clientInfo = s.accept()
    while True:
        data = client.recv(size)
        if data:
            print(data)
            client.send(data) # Echo back to client
except:	
    print("Closing socket")
    client.close()
    s.close()
