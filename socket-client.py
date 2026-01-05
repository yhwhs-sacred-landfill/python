#!/usr/bin/python3

import os
import time
import json
import socket

host = '127.0.0.1'
port = 6900

import alpha
tickers = alpha.get_s_and_p_500()

for n, ticker in enumerate(tickers):
    s = socket.socket()
    s.connect((host, port))

    action = 'buy' if n % 2 else 'sell'

    # talk to server
    request = {'action': action, 'args': (ticker,), 'n': n, 'pid': os.getpid()}
    bytes = json.dumps(request).encode()
    s.send(bytes)

    # listen for response
    bytes = s.recv(1024)
    response = json.loads(bytes.decode())
    print(f"Client got response: {response}")
    s.close()

    time.sleep(0.01)

