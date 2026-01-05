#!/usr/bin/env python3

import sys
import argparse

import zmq

def parse_command_line():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        '-p',
        '--port',
        type = int,
        default = 5556,
        help = "Port on which to look for the pub socket."
    )
    parser.add_argument(
        '-t',
        '--topic',
        type = str,
        default = '10001',
        help = "Filter for messages read from zeromq pub socket.",
    )
    parser.add_argument(
        '-n',
        '--num-updates',
        type = int,
        default = 5,
        help = "Number of updates to listen for before dying."
    )
    args = parser.parse_args(sys.argv[1:])

    return args


def connect(port):
    # Socket to talk to server
    context = zmq.Context()
    socket = context.socket(zmq.SUB)
    print(f"Collecting updates from server on port {port}.")
    socket.connect(f"tcp://localhost:{port}")
    return socket


def listen(port, topic_filter, num_updates):

    socket = connect(port)

    # Subscribe to zipcode, default is NYC, 10001
    topic_bytes = topic_filter.encode() # needs bytes not unicode
    socket.setsockopt(zmq.SUBSCRIBE, topic_bytes)

    total_value = 0
    for update_number in range(num_updates):
        string = socket.recv().decode()
        topic, messagedata = string.split()
        total_value += int(messagedata)
        print(topic, messagedata)

    mean_value = total_value / num_updates
    print(f"Average messagedata value for topic '{topic}' was {mean_value}")


if __name__ == '__main__':
    args = parse_command_line()
    listen(args.port, args.topic, args.num_updates)

