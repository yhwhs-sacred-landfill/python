#!/usr/bin/env python3

import os
import sys
import shlex
import argparse
import threading
from socket import *
from select import select

def parse_command_line(args=None):

    if args is None:
        args = sys.argv[1:]

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "-s",
        "--server",
        action = 'store_true',
        help = "Run a command server."
    )

    parser.add_argument(
        "-c",
        "--client",
        type = str,
        help = "Connect to a command server."
    )

    parser.add_argument(
        "-n",
        "--dry-run",
        action = 'store_true',
        help = "Dry run."
    )

    config = parser.parse_args(args)

    return config

def arp_scan(addrs='localnet'):
    if addrs == 'localnet':
        addrs = f'--{addrs}'
    return os.popen(f"sudo arp-scan -qx {addrs}").read()

class Server:

    shell_commands = {'ls', 'pwd', 'find'}

    def __init__(self, host='', port=20000):
        self.host = host
        self.port = port
        self.addr = (self.host, self.port)
        self.sock = socket(AF_INET, SOCK_STREAM)
        self.sock.bind(self.addr)
        self.sock.listen(1)
        self.thread = threading.Thread(target=self.run)
        self.thread.start()

    def run(self):
        while True:
            self.log(f"Accepting connections on port", self.port)
            conn, addr = self.sock.accept()
            with conn:
                self.log('server: connected to by', addr)
                try:
                    self.handle(conn)
                except Exception as exc:
                    self.log(f"connection raised exception")
                    self.log(f" * connection:", conn)
                    self.log(f" * exception:", exc)

    def log(self, *args, **kwds):
        print(*args, file=sys.stderr, **kwds)

    def handle(self, conn):
        max_request_size = 1024*1024
        data = conn.recv(max_request_size)
        message = self.parse(data)
        conn.sendall(message)

    def error(self, msg):
        return f"ERROR: {msg}\n".encode()

    def message(self, msg):
        return f"{msg}\n".encode()

    def result(self, msg):
        return f"{msg}".encode()

    def readfile(self, arg):
        with open(arg, 'rb') as fp:
            return fp.read()

    def readdir(self, arg):
        return os.popen(f"tar c {arg!r} | gzip | base64").read().encode()

    def parse(self, data):

        data = data.decode()
        arg = data.strip()

        try:

            name, *args = shlex.split(arg)
            cmd = shlex.join([name, *args])

            # help command
            if name == 'help':
                commands = ['get', 'cd', *self._shell_commands]
                return self.message('\n'.join(commands))

            # get command
            if name == 'get':
                if len(args) == 0:
                    return self.error(f"Get what?")
                if len(args) > 1:
                    return self.error(f"Get one thing at a time, please.")
                arg = args[0]
                if os.path.exists(arg):
                    if os.path.isfile(arg):
                        self.log(f"Requested file: {arg!r}")
                        return self.readfile(arg)
                    if os.path.isdir(arg):
                        self.log(f"Requested directory: {arg!r}")
                        return self.readdir(arg)
                return self.error(f'No such file or directory: {arg!r}')

            # python commands
            if name == 'cd':
                assert len(args) == 1
                arg = args[0]
                if arg.startswith('$'):
                    arg = os.getenv(arg[1:], arg)
                os.chdir(arg)
                return self.message(f'Changed directory: {arg!r}')

            # shell commands
            if name in self.shell_commands:
                print(f"Executing command: {cmd!r}")
                result = os.popen(cmd).read()
                return self.result(result)

        except Exception as e:
            return self.error(f"Internal server error: received request {data!r}, raised {e!r}")

        return self.error(f"Unrecognized command: {arg!r}")


class Client:

    def __init__(self, host='', port=20000):
        self.host = host
        self.port = port
        self.addr = (self.host, self.port)
        self.sock = socket(AF_INET, SOCK_STREAM)
        self.sock.connect()

server = Server()
