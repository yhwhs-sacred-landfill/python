#!/usr/bin/python3

import sys
import socket
import threading
import multiprocessing as mp

"""
ADDRESS_FAMILIES = [attr for attr in dir(socket) if attr.startswith('AF')]

[
 'AF_ALG', 'AF_APPLETALK', 'AF_ASH', 'AF_ATMPVC', 'AF_ATMSVC',
 'AF_AX25', 'AF_BLUETOOTH', 'AF_BRIDGE', 'AF_CAN', 'AF_DECnet',
 'AF_ECONET', 'AF_INET', 'AF_INET6', 'AF_IPX', 'AF_IRDA', 'AF_KEY',
 'AF_LLC', 'AF_NETBEUI', 'AF_NETLINK', 'AF_NETROM', 'AF_PACKET',
 'AF_PPPOX', 'AF_QIPCRTR', 'AF_RDS', 'AF_ROSE', 'AF_ROUTE',
 'AF_SECURITY', 'AF_SNA', 'AF_TIPC', 'AF_UNIX', 'AF_UNSPEC',
 'AF_VSOCK', 'AF_WANPIPE', 'AF_X25'
]

AF_INET refers to the address family ipv4.
"""


"""
SOCKET_TYPE = [attr for attr in dir(socket) if attr.startswith('SOCK')]

[
 'SOCK_CLOEXEC', 'SOCK_DGRAM', 'SOCK_NONBLOCK', 'SOCK_RAW',
 'SOCK_RDM', 'SOCK_SEQPACKET', 'SOCK_STREAM'
]

SOCK_STREAM means connection oriented TCP protocol.
"""

DEFAULT_PORT = 5003

def server(addr = '127.0.0.1', port = DEFAULT_PORT):

    s = socket.socket()
    s.bind((addr, port))
    s.listen(1024)

    data_file = '/usr/share/dict/cracklib-small'
    fp = open(data_file)
    while not (line := fp.readline()).startswith('m'):
        pass

    while True:

        line = fp.readline().strip()
        if not line:
            break

        # if we have a line, we can accept a connection.
        conn, addr = s.accept()
        print(f"Server got connection from {addr} on port {port}.")

        try:
            conn.send(line.encode())
        except:
            break
        finally:
            conn.close()

    

def client(addr = '', port = DEFAULT_PORT):

    # if any error occurs during the creation of a socket
    # then a socket.error is thrown.
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    except socket.error as error:
        print(f"socket creation failed with error: {error}")
        sys.exit()

    s.connect((addr, port))

    chunks = []
    BUF_SIZE = 1024
    while True:
        packet = s.recv(BUF_SIZE)
        chunks.append(packet.decode())
        if len(packet) < BUF_SIZE:
            break

    data = ''.join(chunks)
    print(data)
    s.close()


def clients(n, addr = '', port = DEFAULT_PORT):

    threads = [threading.Thread(target = client, args = (addr, port))
        for k in range(n)]

    [thread.start() for thread in threads]
    [thread.join() for thread in threads]
    print(f"All clients finished.")

def usage():
    print(f"{sys.argv[0]} [s|c]")
    sys.exit(1)

if len(sys.argv) == 1:
    usage()
elif sys.argv[1] == 'c':
    clients(10_000)
elif sys.argv[1] == 's':
    server()
else:
    usage()
