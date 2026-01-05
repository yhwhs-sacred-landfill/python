#!/usr/bin/python3

import socket

def recvmsg(s):
    msg = ""
    while True:
        data    = s.recv(1)
        try:    data = data.decode("utf-8")
        except: data = str(data)[2:-1] # slice changes b'\xYY' to \xYY
        if      len(data) == 0: break
        msg += data
    return msg

def openSocketTo(hostname, port = 80):
    s = socket.socket()
    host = socket.gethostbyname(hostname)
    s.connect((host, port))
    return s


getRequest = b"""
GET /
User-Agent: DennisRichie (PDP-11)
Referer: /dev/null
From: (see User-Agent)
Authorization: Of course
"""

# A "PUT /stuff" request to icanhazip.com returns a funny message :D
s = openSocketTo("textfiles.com")
s.send(getRequest)

msg = recvmsg(s)
print(msg)

s.close()
