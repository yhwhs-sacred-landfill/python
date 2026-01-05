#!/usr/bin/env python3

# Zeromq rot13 client in python.
# Connects REQ socket to tcp://localhost:5555

import zmq
import random


def random_words():
    words = open('/usr/share/cracklib/cracklib-small').read().splitlines()
    while True:
        yield random.choice(words)


def main():

    context = zmq.Context()

    #  Socket to talk to server
    print("Connecting to rot13 server...")
    socket = context.socket(zmq.REQ)
    socket.connect("tcp://localhost:5555")

    #  Do 10 requests, waiting each time for a response.
    for message in random_words():

        print(f"Sending {message}")
        message = message.encode()
        socket.send(message)

        #  Get the reply.
        response = socket.recv()
        response = response.decode()
        print(f"Received reply '{response}' for message {message}")

if __name__ == '__main__':
    main()
