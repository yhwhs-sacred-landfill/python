#!/usr/bin/env python3

# Zeromq rot13 server in Python
# Binds REP socket to tcp://*:5555

import os
import zmq
import textwrap

def rot13(message):
    command = textwrap.dedent(f"""\
    rot13 << "EOF"
    {message}
    EOF
    """)
    result = os.popen(command).read().strip('\n')
    return result


def main():

    context = zmq.Context()
    socket = context.socket(zmq.REP)
    socket.bind("tcp://*:5555")

    while True:

        #  Wait for next request from client
        message = socket.recv()

        print(f"Received request: {message}")

        #  Do some 'work'
        message = message.decode()
        response = rot13(message)
        response = response.encode()

        #  Send reply back to client
        socket.send(response)

if __name__ == '__main__':
    main()
