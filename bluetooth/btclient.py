#!/usr/bin/env python3

"""
btclient.py

A simple Python script to send messages to a
server over Bluetooth using Python sockets.
"""

import os
import socket

# TODO: discover this, can't do it local in general.
# This is ALMOST the same as the machine's ethernet mac
# address, but off by the final nybl.
# servermac = os.popen("hciconfig | grep -Po '(?<=BD Address: )\S+'").read().strip()
#servermac = '68:3E:26:46:9B:18' # turing
servermac = '94:65:9C:39:9C:BF' # shannon

port = 4
s = socket.socket(socket.AF_BLUETOOTH, socket.SOCK_STREAM, socket.BTPROTO_RFCOMM)
s.connect((servermac, port))
while True:
    try:
        text = input()
    except KeyboardInterrupt:
        break
    else:
        s.send(text.encode())
s.close()
