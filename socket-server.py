#!/usr/bin/python3

import json
import socket

trader = socket.socket()
trader.connect(('127.0.0.1', 8001))

def sell(args, pid):
    message = f"{pid} sold: {args}\n".encode()
    trader.send(message)
    return message.decode()

def buy(args, pid):
    message = f"{pid} bought: {args}\n".encode()
    trader.send(message)
    return message.decode()

def handle(request):
    action = request['action']
    args = request['args']
    pid = request['pid']
    if action == 'buy':
        return {'result': buy(args, pid)}
    if action == 'sell':
        return {'result': sell(args, pid)}
    return {'error': f"Unknown action: {action}"}

s = socket.socket()
host = '127.0.0.1'
port = 6900
s.bind((host, port))

s.listen(5)
while True:
    c, addr = s.accept()

    bytes = c.recv(1024)
    request = json.loads(bytes.decode())

    print(f"Server handling request: {request}")

    response = handle(request)
    bytes = json.dumps(response).encode()
    c.send(bytes)

    c.close()

