#!/usr/bin/env python3

import sys
import time
import random

import zmq

if len(sys.argv) > 1:
    port = int(sys.argv[1])
    int(port)
else:
    port = 5556

context = zmq.Context()
socket = context.socket(zmq.PUB)
socket.bind(f"tcp://*:{port}")

# Data is published along with a topic.
# The subscribers usually sets a filter
# on these topics for topic of their interests.

while True:
    topic = random.randrange(9999,10005)
    messagedata = random.randrange(1, 215) - 80
    print(f"{topic} {messagedata}")
    socket.send(f"{topic} {messagedata}".encode())
    time.sleep(1)

