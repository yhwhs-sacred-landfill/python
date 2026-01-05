#!/usr/bin/env python3
"""
A simple Python script to send messages
to a server over Bluetooth using PyBluez.
"""

import os
import bluetooth

#servermac = '68:3E:26:46:9B:18' # turing
servermac = '94:65:9C:39:9C:BF' # shannon

port = 4
s = bluetooth.BluetoothSocket(bluetooth.RFCOMM)
s.connect((servermac, port))
while True:
    text = input()
    if text == "quit":
        break
    s.send(text)
sock.close()
