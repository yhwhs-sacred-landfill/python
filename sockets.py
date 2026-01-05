#!/usr/bin/env python3

# https://docs.python.org/3/library/socket.html

import os
import sys
import time
import socket

import multiprocessing as mp

# ADDRESS FAMILIES
# ================
# These are also accessible as IntEnums via
# socket.AddressFamily.AF_INET, etc.
from socket import AF_INET
from socket import AF_INET6
from socket import AF_UNIX
from socket import AF_BLUETOOTH
from socket import AF_NETLINK   # For clustered computing environments
from socket import AF_ALG       # Linux-only socket interface to kernel cryptography
from socket import AF_VSOCK     # For communication between virtual machines and their hosts
from socket import AF_PACKET    # Low-level interface directly to network devices

# SOCKET TYPES
# ============
# These are also accessible as IntEnums via
# socket.SocketKind.SOCK_STREAM, etc.
# 
# The Python documentation says
# "Only SOCK_STREAM and SOCK_DGRAM appear to be generally useful.
#
# However, STREAM, DGRAM, and SEQPACKET all show up in the output
# of `netstat --all --programs --wide` on my linux laptop.
# Slack and Chrome both seem to be using SEQPACKET sockets.
from socket import SOCK_STREAM
from socket import SOCK_DGRAM
from socket import SOCK_SEQPACKET
from socket import SOCK_RAW
from socket import SOCK_RDM

# These two constants, if defined, can be combined
# with the socket types and allow you to set some
# flags atomically (thus avoiding possible race conditions
# and the need for separate calls).
from socket import SOCK_CLOEXEC
from socket import SOCK_NONBLOCK

if True:
    if len(sys.argv) > 1 and sys.argv[1] in {'-s', '--server'}:
        server = True
    else:
        server = False

s = socket.socket(AF_INET, SOCK_STREAM)
#s = socket.socket(AF_INET, SOCK_DGRAM)

address = ('127.0.0.1', 9001)

def handler(q, char=b'\n'):
    prev_chunk = b''
    lines = []
    while True:
        chunk = prev_chunk + q.get()
        if len(chunk) == 0:
            break
        while True:
            index = chunk.find(char)
            if index >= 0:
                line = chunk[:index].decode()
                chunk = chunk[index+1:]
                print(f"{line}")
            if index == -1:
                prev_chunk = chunk
                break

if server:
    # server
    print(f"Binding to {address}.")
    s.bind(address)
    print(f"Listening on {address}.")
    max_connections = 5
    s.listen(max_connections)
    while True:
        # accept connections from outside
        (clientsocket, address) = s.accept()
        # now do something with the clientsocket
        # in this case, we'll pretend this is a threaded server
        #ct = client_thread(clientsocket)
        #ct.run()
        path = os.getenv("PEOPLE")
        message = os.popen(f"""find "{path}" -type f;""").read()
        clientsocket.send(message.encode())
else:
    # client
    print(f"Connecting to {address}.", file=sys.stderr)
    s.settimeout(1)
    s.connect(address)
    print(f"Connected to {address}.", file=sys.stderr)
    q = mp.Queue()
    p = mp.Process(target=handler, args=(q,))
    p.start()
    while True:
        try:
            response = s.recv(4096)
        except socket.timeout:
            break
        if len(response) == 0:
            break
        #time.sleep(0.001)
        q.put(response)
        #print(response)

print(f"Client cleaning up.", file=sys.stderr)
p.terminate()
print(f"Client exiting.", file=sys.stderr)
